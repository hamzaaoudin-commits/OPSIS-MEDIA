package com.strawberryproduction.opsis;

import android.app.AlarmManager;
import android.app.PendingIntent;
import android.appwidget.AppWidgetManager;
import android.appwidget.AppWidgetProvider;
import android.content.ComponentName;
import android.content.Context;
import android.content.Intent;
import android.content.res.Configuration;
import android.graphics.Bitmap;
import android.graphics.BitmapFactory;
import android.graphics.Canvas;
import android.graphics.Color;
import android.graphics.LinearGradient;
import android.graphics.Matrix;
import android.graphics.Paint;
import android.graphics.Path;
import android.graphics.RectF;
import android.graphics.Shader;
import android.graphics.Typeface;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.text.Layout;
import android.text.StaticLayout;
import android.text.TextPaint;
import android.text.TextUtils;
import android.widget.RemoteViews;
import androidx.core.content.res.ResourcesCompat;
import java.io.ByteArrayOutputStream;
import java.io.File;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.nio.charset.StandardCharsets;
import java.util.Calendar;
import java.util.HashSet;
import java.util.Locale;
import java.util.Set;
import java.util.TimeZone;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import org.json.JSONArray;
import org.json.JSONException;
import org.json.JSONObject;

/**
 * Widget « Histoire du jour ». Il lit widget.json et les couvertures sur le site : il change chaque jour même si l'app
 * n'est pas ouverte, et suit les corrections sans mise à jour par le Play Store. Le dessin est fait dans une image,
 * parce que les lanceurs Android ne savent pas utiliser les polices d'une app.
 */
public class OpsisWidget extends AppWidgetProvider {

    private static final String SITE = "https://opsis-alpha.vercel.app/widget/";
    private static final String ACTION_JOUR = "com.strawberryproduction.opsis.WIDGET_JOUR";
    private static final int ENCRE = 0xFF09090A, OS = 0xFFEDE6DA, ETIQUETTE = 0xFFD2232C;
    static final ExecutorService FIL = Executors.newSingleThreadExecutor();

    static class Histoire {
        String id, titre, image, avant, dos, synopsis = "";
        int minutes, haut = ENCRE, bas = ENCRE;
        /** couverture claire : texte foncé */
        boolean clair;
    }

    @Override
    public void onUpdate(Context c, AppWidgetManager m, int[] ids) {
        lancer(c, true);
    }

    @Override
    public void onAppWidgetOptionsChanged(Context c, AppWidgetManager m, int id, Bundle options) {
        lancer(c, false);
    }

    @Override
    public void onReceive(Context c, Intent i) {
        if (ACTION_JOUR.equals(i.getAction())) lancer(c, true);
        else super.onReceive(c, i);
    }

    @Override
    public void onDisabled(Context c) {
        if (OpsisMiniCover.ids(c).length > 0) return;
        AlarmManager a = (AlarmManager) c.getSystemService(Context.ALARM_SERVICE);
        if (a != null) a.cancel(alarme(c));
    }

    /** appelé à chaque ouverture de l'app */
    static void rafraichir(Context c) {
        if (ids(c).length > 0 || OpsisMiniCover.ids(c).length > 0) c.sendBroadcast(new Intent(c, OpsisWidget.class).setAction(ACTION_JOUR));
    }

    private static int[] ids(Context c) {
        return AppWidgetManager.getInstance(c).getAppWidgetIds(new ComponentName(c, OpsisWidget.class));
    }

    private static PendingIntent alarme(Context c) {
        return PendingIntent.getBroadcast(c, 0, new Intent(c, OpsisWidget.class).setAction(ACTION_JOUR), PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);
    }

    private void lancer(Context contexte, boolean reseau) {
        travailler(contexte, reseau, goAsync());
    }

    /** les deux widgets (large et mini-cover) partagent la même mise à jour */
    static void travailler(Context contexte, boolean reseau, PendingResult fin) {
        final Context c = contexte.getApplicationContext();
        FIL.execute(() -> {
            try {
                if (ids(c).length == 0 && OpsisMiniCover.ids(c).length == 0) return;
                dessinerTous(c); /* tout de suite, avec ce qui est déjà sur le téléphone */
                OpsisMiniCover.dessinerTous(c);
                if (reseau && telecharger(c)) {
                    dessinerTous(c);
                    OpsisMiniCover.dessinerTous(c);
                }
                programmerMinuit(c);
            } catch (Throwable ignored) {
                /* un widget ne doit jamais faire planter l'app */
            } finally {
                if (fin != null) fin.finish();
            }
        });
    }

    /** juste après minuit : nouvelle histoire (les images des deux jours suivants sont déjà là) */
    private static void programmerMinuit(Context c) {
        AlarmManager a = (AlarmManager) c.getSystemService(Context.ALARM_SERVICE);
        if (a == null) return;
        Calendar m = Calendar.getInstance();
        m.add(Calendar.DAY_OF_YEAR, 1);
        m.set(Calendar.HOUR_OF_DAY, 0);
        m.set(Calendar.MINUTE, 0);
        m.set(Calendar.SECOND, 20);
        a.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, m.getTimeInMillis(), alarme(c));
    }

    /* ---------- données ---------- */

    static File dossier(Context c) {
        File d = new File(c.getFilesDir(), "widget");
        d.mkdirs();
        return d;
    }

    private static byte[] lire(InputStream in) throws IOException {
        try (InputStream i = in) {
            ByteArrayOutputStream o = new ByteArrayOutputStream();
            byte[] t = new byte[16384];
            int n;
            while ((n = i.read(t)) > 0) o.write(t, 0, n);
            return o.toByteArray();
        }
    }

    private static byte[] chercher(String nom) throws IOException {
        HttpURLConnection h = (HttpURLConnection) new URL(SITE + nom).openConnection();
        h.setConnectTimeout(4000);
        h.setReadTimeout(4000);
        h.setUseCaches(false);
        try {
            if (h.getResponseCode() != 200) throw new IOException("HTTP " + h.getResponseCode());
            return lire(h.getInputStream());
        } finally {
            h.disconnect();
        }
    }

    private static void ecrire(File f, byte[] b) throws IOException {
        File t = new File(f.getPath() + ".tmp");
        try (FileOutputStream o = new FileOutputStream(t)) {
            o.write(b);
        }
        if (!t.renameTo(f)) throw new IOException("écriture");
    }

    private static JSONObject valide(byte[] b) throws JSONException {
        JSONObject o = new JSONObject(new String(b, StandardCharsets.UTF_8));
        if (o.getJSONArray("days").length() == 0 || o.getJSONObject("s").length() == 0 || o.getString("from").length() != 10) throw new JSONException("vide");
        return o;
    }

    /** la dernière version reçue, sinon celle livrée avec l'app */
    static JSONObject local(Context c) {
        try {
            return valide(lire(new FileInputStream(new File(dossier(c), "widget.json"))));
        } catch (Exception e) {
            try {
                return valide(lire(c.getAssets().open("public/widget/widget.json")));
            } catch (Exception e2) {
                return null;
            }
        }
    }

    static Histoire histoire(JSONObject o, int decalage) {
        if (o == null) return null;
        try {
            String[] p = o.getString("from").split("-");
            Calendar u = Calendar.getInstance(TimeZone.getTimeZone("UTC"));
            u.clear();
            u.set(Integer.parseInt(p[0]), Integer.parseInt(p[1]) - 1, Integer.parseInt(p[2]));
            long debut = u.getTimeInMillis() / 86400000L;
            Calendar j = Calendar.getInstance();
            u.clear();
            u.set(j.get(Calendar.YEAR), j.get(Calendar.MONTH), j.get(Calendar.DAY_OF_MONTH));
            long n = u.getTimeInMillis() / 86400000L - debut + decalage;
            JSONArray jours = o.getJSONArray("days");
            int l = jours.length();
            Histoire h = new Histoire();
            h.id = jours.getString((int) (((n % l) + l) % l));
            JSONArray s = o.getJSONObject("s").getJSONArray(h.id);
            h.titre = s.getString(0);
            h.minutes = s.getInt(1);
            h.image = h.id + "-" + s.getString(2) + ".jpg";
            if (s.length() > 4) {
                h.avant = "c-" + h.id + "-" + s.getString(3) + "-a.webp";
                h.dos = "c-" + h.id + "-" + s.getString(3) + "-b.webp";
                h.synopsis = s.getString(4);
            }
            JSONArray col = s.optJSONArray(5);
            if (col != null && col.length() > 2) {
                h.haut = Color.parseColor(col.getString(0));
                h.bas = Color.parseColor(col.getString(1));
                h.clair = col.getInt(2) == 1;
            }
            return h;
        } catch (Exception e) {
            return null;
        }
    }

    /** vrai s'il faut redessiner */
    private static boolean telecharger(Context c) {
        boolean neuf = false;
        try {
            byte[] b = chercher("widget.json");
            valide(b);
            ecrire(new File(dossier(c), "widget.json"), b);
            neuf = true;
        } catch (Exception ignored) {
            /* hors ligne : on garde la dernière version */
        }
        JSONObject o = local(c);
        Set<String> utiles = new HashSet<>();
        boolean complet = o != null;
        boolean large = ids(c).length > 0, mini = OpsisMiniCover.ids(c).length > 0;
        for (int k = 0; k < 3; k++) {
            Histoire h = histoire(o, k);
            if (h == null) continue;
            String[] noms = { large ? h.image : null, large || mini ? h.avant : null, mini ? h.dos : null };
            for (String nom : noms) {
                if (nom == null) continue;
                utiles.add(nom);
                File f = new File(dossier(c), nom);
                if (f.exists()) continue;
                try {
                    byte[] b = chercher(nom);
                    if (BitmapFactory.decodeByteArray(b, 0, b.length) == null) throw new IOException("image");
                    ecrire(f, b);
                    neuf = true;
                } catch (Exception e) {
                    complet = false;
                }
            }
            if (!complet) break;
        }
        if (complet) {
            File[] tous = dossier(c).listFiles();
            if (tous != null) for (File f : tous) if ((f.getName().endsWith(".jpg") || f.getName().endsWith(".webp")) && !utiles.contains(f.getName())) f.delete();
        }
        return neuf;
    }

    /* ---------- dessin ---------- */

    private static void dessinerTous(Context c) {
        AppWidgetManager m = AppWidgetManager.getInstance(c);
        Histoire h = histoire(local(c), 0);
        Bitmap cover = h == null ? null : BitmapFactory.decodeFile(new File(dossier(c), h.image).getPath());
        Bitmap face = h == null || h.avant == null ? null : BitmapFactory.decodeFile(new File(dossier(c), h.avant).getPath());
        for (int id : ids(c)) {
            RemoteViews v = new RemoteViews(c.getPackageName(), R.layout.opsis_widget);
            v.setImageViewBitmap(R.id.opsis_widget_image, image(c, m.getAppWidgetOptions(id), h, cover, face));
            v.setContentDescription(R.id.opsis_widget_image, h == null ? "OPSIS, histoire du jour" : "Histoire du jour : " + h.titre + ", " + h.minutes + " minutes. " + h.synopsis);
            Intent i = new Intent(Intent.ACTION_VIEW, Uri.parse(h == null ? "opsis://jour" : "opsis://histoire/" + h.id), c, MainActivity.class);
            i.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK | Intent.FLAG_ACTIVITY_SINGLE_TOP);
            v.setOnClickPendingIntent(R.id.opsis_widget_image, PendingIntent.getActivity(c, 1, i, PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE));
            m.updateAppWidget(id, v);
        }
    }

    private static Bitmap image(Context c, Bundle o, Histoire h, Bitmap cover, Bitmap face) {
        boolean paysage = c.getResources().getConfiguration().orientation == Configuration.ORIENTATION_LANDSCAPE;
        int wdp = o == null ? 0 : o.getInt(paysage ? AppWidgetManager.OPTION_APPWIDGET_MAX_WIDTH : AppWidgetManager.OPTION_APPWIDGET_MIN_WIDTH);
        int hdp = o == null ? 0 : o.getInt(paysage ? AppWidgetManager.OPTION_APPWIDGET_MIN_HEIGHT : AppWidgetManager.OPTION_APPWIDGET_MAX_HEIGHT);
        if (wdp <= 0) wdp = 250;
        if (hdp <= 0) hdp = 120;
        float d = c.getResources().getDisplayMetrics().density;
        /* une image trop lourde serait refusée par le lanceur */
        d = Math.min(d, (float) Math.sqrt(1200000f / (wdp * (float) hdp)));
        float w = wdp * d, ht = hdp * d;
        Bitmap b = Bitmap.createBitmap(Math.round(w), Math.round(ht), Bitmap.Config.ARGB_8888);
        Canvas k = new Canvas(b);
        float r = 20 * d;
        if (Build.VERSION.SDK_INT >= 31) r = c.getResources().getDimension(android.R.dimen.system_app_widget_background_radius) / c.getResources().getDisplayMetrics().density * d;
        Path arrondi = new Path();
        arrondi.addRoundRect(new RectF(0, 0, w, ht), r, r, Path.Direction.CW);
        Paint fond = new Paint(Paint.ANTI_ALIAS_FLAG);
        fond.setColor(ENCRE);
        k.drawPath(arrondi, fond);
        k.save();
        k.clipPath(arrondi);
        Typeface tTitre = police(c, R.font.opsis_titre), tTexte = police(c, R.font.opsis_texte);
        String titre = (h == null ? "Votre histoire du jour" : h.titre).toUpperCase(Locale.FRENCH);
        String duree = h == null ? "" : h.minutes + " min";
        if (wdp > hdp * 1.35f) {
            /* large : la vraie couverture (titre et durée dessus) et le synopsis à côté, sur les couleurs de la quatrième */
            if (h != null) {
                fond.setShader(new LinearGradient(0, 0, 0, ht, h.haut, h.bas, Shader.TileMode.CLAMP));
                k.drawRect(0, 0, w, ht, fond);
                fond.setShader(null);
            }
            int encre = h != null && h.clair ? 0xFF141210 : OS;
            float m = 8 * d, hc = ht - 2 * m, lc = hc * 2 / 3;
            if (lc > w * 0.4f) {
                lc = w * 0.4f;
                hc = lc * 1.5f;
            }
            RectF rc = new RectF(m, (ht - hc) / 2, m + lc, (ht + hc) / 2);
            float rr = Math.min(Math.max(6 * d, r - m), lc * 0.15f);
            Path pc = new Path();
            pc.addRoundRect(rc, rr, rr, Path.Direction.CW);
            Paint ombre = new Paint(Paint.ANTI_ALIAS_FLAG);
            ombre.setColor(ENCRE);
            ombre.setShadowLayer(6 * d, 0, 2 * d, 0x66000000);
            k.drawPath(pc, ombre);
            k.save();
            k.clipPath(pc);
            couverture(k, face != null ? face : cover, rc);
            k.restore();
            boolean bas = hdp < 95;
            float x = rc.right + 13 * d, lt = w - x - 14 * d, y = (bas ? 9 : 13) * d;
            TextPaint p = pinceau(tTexte, 9.5f * d, (encre & 0xFFFFFF) | 0xBF000000);
            p.setLetterSpacing(0.06f);
            k.drawText(TextUtils.ellipsize("HISTOIRE DU JOUR", p, lt, TextUtils.TruncateAt.END).toString(), x, y - p.ascent() * 0.8f, p);
            y += p.getTextSize() * 1.45f;
            String texte = h == null ? "Votre histoire du jour" : h.synopsis.isEmpty() ? h.titre : h.synopsis;
            StaticLayout s = resume(texte, police(c, R.font.opsis_lecture), encre, 18 * d, 14 * d, lt, ht - y - (bas ? 7 : 11) * d);
            k.save();
            k.translate(x, y);
            s.draw(k);
            k.restore();
        } else {
            /* carré ou haut : la couverture en plein, comme une affiche */
            couverture(k, cover, new RectF(0, 0, w, ht));
            Paint ombre = new Paint();
            ombre.setShader(new LinearGradient(0, ht * 0.2f, 0, ht, new int[] { 0x0009090A, 0xB309090A, 0xF209090A }, new float[] { 0f, 0.52f, 1f }, Shader.TileMode.CLAMP));
            k.drawRect(0, ht * 0.2f, w, ht, ombre);
            float e = Math.max(0.85f, Math.min(1.6f, Math.min(wdp, hdp) / 160f)), g = 13 * d * e, tp = 9.5f * d * e;
            StaticLayout s = ajuster(titre, tTitre, 23 * d * e, 13 * d, w - 2 * g, ht * 0.5f, 3);
            float y = ht - g - s.getHeight();
            k.save();
            k.translate(g, y);
            s.draw(k);
            k.restore();
            TextPaint p = pinceau(tTexte, tp * 0.92f, OS);
            p.setLetterSpacing(0.05f);
            String nom = TextUtils.ellipsize("HISTOIRE DU JOUR", p, w - 2 * g - tp * 1.2f, TextUtils.TruncateAt.END).toString();
            fond.setColor(ETIQUETTE);
            RectF e1 = new RectF(g, y - tp * 2.2f, g + p.measureText(nom) + tp * 1.2f, y - tp * 0.5f);
            k.drawRoundRect(e1, tp * 0.35f, tp * 0.35f, fond);
            k.drawText(nom, g + tp * 0.6f, e1.centerY() - (p.ascent() + p.descent()) / 2, p);
            if (h != null) {
                TextPaint q = pinceau(tTexte, tp, OS);
                String t = duree.toUpperCase(Locale.FRENCH);
                float l = q.measureText(t);
                fond.setColor(0x9909090A);
                RectF pastille = new RectF(w - g - l - tp * 1.4f, g, w - g, g + tp * 1.8f);
                k.drawRoundRect(pastille, tp, tp, fond);
                k.drawText(t, pastille.left + tp * 0.7f, g + tp * 1.25f, q);
            }
        }
        k.restore();
        return b;
    }

    private static Typeface police(Context c, int id) {
        try {
            Typeface t = ResourcesCompat.getFont(c, id);
            if (t != null) return t;
        } catch (Exception ignored) {
            /* police du téléphone à la place */
        }
        return Typeface.DEFAULT_BOLD;
    }

    private static TextPaint pinceau(Typeface t, float taille, int couleur) {
        TextPaint p = new TextPaint(Paint.ANTI_ALIAS_FLAG);
        p.setTypeface(t);
        p.setTextSize(taille);
        p.setColor(couleur);
        return p;
    }

    /** la plus grande taille qui tient dans la place, sans couper un mot en deux */
    private static StaticLayout ajuster(String s, Typeface t, float max, float min, float largeur, float hauteur, int lignes) {
        float taille = max;
        while (true) {
            TextPaint p = pinceau(t, taille, OS);
            float mot = 0;
            for (String m : s.split("\\s+")) mot = Math.max(mot, p.measureText(m));
            StaticLayout l = StaticLayout.Builder.obtain(s, 0, s.length(), p, Math.max(1, (int) largeur))
                .setAlignment(Layout.Alignment.ALIGN_NORMAL)
                .setIncludePad(false)
                .setBreakStrategy(Layout.BREAK_STRATEGY_HIGH_QUALITY)
                .setHyphenationFrequency(Layout.HYPHENATION_FREQUENCY_NONE)
                .setMaxLines(lignes)
                .setEllipsize(TextUtils.TruncateAt.END)
                .build();
            boolean coupe = l.getLineCount() > 0 && l.getEllipsisCount(l.getLineCount() - 1) > 0;
            if (taille <= min || (!coupe && l.getHeight() <= hauteur && mot <= largeur)) return l;
            taille = Math.max(min, taille * 0.94f);
        }
    }

    /** 7 lignes au plus : la plus grande taille où tout tient, sans descendre sous « min » ; au-delà, « … » */
    private static StaticLayout resume(String s, Typeface t, int couleur, float max, float min, float largeur, float hauteur) {
        float taille = max;
        int lignes = 7;
        while (true) {
            StaticLayout l = StaticLayout.Builder.obtain(s, 0, s.length(), pinceau(t, taille, couleur), Math.max(1, (int) largeur))
                .setIncludePad(false)
                .setLineSpacing(0, 1.12f)
                .setBreakStrategy(Layout.BREAK_STRATEGY_SIMPLE)
                .setHyphenationFrequency(Layout.HYPHENATION_FREQUENCY_NONE)
                .setMaxLines(lignes)
                .setEllipsize(TextUtils.TruncateAt.END)
                .build();
            boolean coupe = l.getLineCount() > 0 && l.getEllipsisCount(l.getLineCount() - 1) > 0;
            boolean tient = l.getHeight() <= hauteur;
            if (tient && (!coupe || taille <= min) || lignes == 1 && taille <= min) return l;
            if (taille > min) taille = Math.max(min, taille - max * 0.02f);
            else lignes--;
        }
    }

    private static void couverture(Canvas k, Bitmap b, RectF r) {
        Paint p = new Paint(Paint.ANTI_ALIAS_FLAG | Paint.FILTER_BITMAP_FLAG);
        if (b == null) {
            p.setShader(new LinearGradient(0, r.top, 0, r.bottom, 0xFF520D12, ENCRE, Shader.TileMode.CLAMP));
            k.drawRect(r, p);
            return;
        }
        float z = Math.max(r.width() / b.getWidth(), r.height() / b.getHeight());
        Matrix m = new Matrix();
        m.setScale(z, z);
        m.postTranslate(r.left + (r.width() - b.getWidth() * z) / 2, r.top + (r.height() - b.getHeight() * z) / 2);
        k.save();
        k.clipRect(r);
        k.drawBitmap(b, m, p);
        k.restore();
    }
}
