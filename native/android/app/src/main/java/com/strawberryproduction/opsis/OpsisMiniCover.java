package com.strawberryproduction.opsis;

import android.app.AlarmManager;
import android.app.PendingIntent;
import android.appwidget.AppWidgetManager;
import android.appwidget.AppWidgetProvider;
import android.content.ComponentName;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;
import android.content.res.Configuration;
import android.graphics.Bitmap;
import android.graphics.BitmapFactory;
import android.graphics.BitmapShader;
import android.graphics.Canvas;
import android.graphics.LinearGradient;
import android.graphics.Matrix;
import android.graphics.Paint;
import android.graphics.RectF;
import android.graphics.Shader;
import android.net.Uri;
import android.os.Bundle;
import android.widget.RemoteViews;
import java.io.File;

/**
 * Widget « Mini-cover » : la couverture du jour au format affiche. Un toucher la retourne sur sa quatrième de couverture ;
 * de dos, un toucher ouvre l'histoire et la flèche revient à la couverture. Elle se remet toute seule après quelques minutes.
 */
public class OpsisMiniCover extends AppWidgetProvider {

    private static final String ACTION_RETOURNER = "com.strawberryproduction.opsis.CARTE_RETOURNER";
    private static final String ACTION_REMETTRE = "com.strawberryproduction.opsis.CARTE_REMETTRE";
    private static final long DUREE = 180000L;

    static int[] ids(Context c) {
        return AppWidgetManager.getInstance(c).getAppWidgetIds(new ComponentName(c, OpsisMiniCover.class));
    }

    @Override
    public void onUpdate(Context c, AppWidgetManager m, int[] ids) {
        OpsisWidget.travailler(c, true, goAsync());
    }

    @Override
    public void onAppWidgetOptionsChanged(Context c, AppWidgetManager m, int id, Bundle options) {
        OpsisWidget.travailler(c, false, goAsync());
    }

    @Override
    public void onDeleted(Context c, int[] ids) {
        SharedPreferences.Editor e = etat(c).edit();
        for (int id : ids) e.remove("" + id);
        e.apply();
    }

    @Override
    public void onReceive(Context c, Intent i) {
        String a = i.getAction();
        if (ACTION_RETOURNER.equals(a) || ACTION_REMETTRE.equals(a)) {
            int id = i.getIntExtra(AppWidgetManager.EXTRA_APPWIDGET_ID, 0);
            if (id != 0) montrer(c, id, ACTION_RETOURNER.equals(a));
        } else super.onReceive(c, i);
    }

    private static SharedPreferences etat(Context c) {
        return c.getSharedPreferences("opsis_carte", Context.MODE_PRIVATE);
    }

    /** ne change que la face affichée : l'animation part tout de suite, sans rien redessiner */
    private static void montrer(Context c, int id, boolean dos) {
        if (etat(c).getBoolean("" + id, false) == dos) return;
        etat(c).edit().putBoolean("" + id, dos).commit();
        RemoteViews v = new RemoteViews(c.getPackageName(), R.layout.opsis_minicover);
        v.setDisplayedChild(R.id.carte, dos ? 1 : 0);
        AppWidgetManager.getInstance(c).partiallyUpdateAppWidget(id, v);
        AlarmManager a = (AlarmManager) c.getSystemService(Context.ALARM_SERVICE);
        if (a == null) return;
        PendingIntent retour = action(c, ACTION_REMETTRE, id);
        if (dos) a.set(AlarmManager.RTC, System.currentTimeMillis() + DUREE, retour);
        else a.cancel(retour);
    }

    private static PendingIntent action(Context c, String action, int id) {
        Intent i = new Intent(c, OpsisMiniCover.class).setAction(action).putExtra(AppWidgetManager.EXTRA_APPWIDGET_ID, id);
        i.addFlags(Intent.FLAG_RECEIVER_FOREGROUND);
        return PendingIntent.getBroadcast(c, id, i, PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);
    }

    static void dessinerTous(Context c) {
        int[] ids = ids(c);
        if (ids.length == 0) return;
        AppWidgetManager m = AppWidgetManager.getInstance(c);
        OpsisWidget.Histoire h = OpsisWidget.histoire(OpsisWidget.local(c), 0);
        File d = OpsisWidget.dossier(c);
        Bitmap avant = h == null || h.avant == null ? null : BitmapFactory.decodeFile(new File(d, h.avant).getPath());
        Bitmap dos = h == null || h.dos == null ? null : BitmapFactory.decodeFile(new File(d, h.dos).getPath());
        String jour = h == null ? "" : h.id;
        boolean nouvelle = !jour.equals(etat(c).getString("histoire", ""));
        if (nouvelle) etat(c).edit().putString("histoire", jour).apply();
        for (int id : ids) {
            if (nouvelle) montrer(c, id, false); /* nouvelle histoire : on revient à la couverture */
            Bundle o = m.getAppWidgetOptions(id);
            float e = c.getResources().getDisplayMetrics().density;
            boolean paysage = c.getResources().getConfiguration().orientation == Configuration.ORIENTATION_LANDSCAPE;
            int w = o.getInt(paysage ? AppWidgetManager.OPTION_APPWIDGET_MAX_WIDTH : AppWidgetManager.OPTION_APPWIDGET_MIN_WIDTH);
            int ht = o.getInt(paysage ? AppWidgetManager.OPTION_APPWIDGET_MIN_HEIGHT : AppWidgetManager.OPTION_APPWIDGET_MAX_HEIGHT);
            if (w <= 0) w = 160;
            if (ht <= 0) ht = 240;
            /* la carte garde toujours les proportions d'une couverture (2 sur 3), centrée dans la place disponible */
            float l = Math.min(w, ht * 2f / 3f), hc = l * 1.5f;
            int bx = Math.round((w - l) / 2 * e), by = Math.round((ht - hc) / 2 * e), coin = Math.round(l * 0.26f * e);
            RemoteViews v = new RemoteViews(c.getPackageName(), R.layout.opsis_minicover);
            v.setImageViewBitmap(R.id.carte_avant, face(avant, l * e));
            v.setImageViewBitmap(R.id.carte_dos, face(dos == null ? avant : dos, l * e));
            v.setViewPadding(R.id.carte_retour_zone, bx, by, bx, by);
            v.setViewPadding(R.id.carte_retour, coin, coin, 0, 0); /* zone de toucher de la flèche, en bas à droite */
            String nom = h == null ? "Histoire du jour" : h.titre + ", " + h.minutes + " minutes";
            v.setContentDescription(R.id.carte_avant, nom + ". Touchez pour lire le résumé.");
            v.setContentDescription(R.id.carte_dos, nom + ". " + (h == null ? "" : h.synopsis) + " Touchez pour lire l'histoire.");
            v.setOnClickPendingIntent(R.id.carte_avant, action(c, ACTION_RETOURNER, id));
            v.setOnClickPendingIntent(R.id.carte_retour, action(c, ACTION_REMETTRE, id));
            Intent i = new Intent(Intent.ACTION_VIEW, Uri.parse(h == null ? "opsis://jour" : "opsis://histoire/" + h.id), c, MainActivity.class);
            i.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK | Intent.FLAG_ACTIVITY_SINGLE_TOP);
            v.setOnClickPendingIntent(R.id.carte_dos, PendingIntent.getActivity(c, 2, i, PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE));
            m.updateAppWidget(id, v);
        }
    }

    /** une face, coins arrondis, à la taille utile (une image trop lourde serait refusée par l'écran d'accueil) */
    private static Bitmap face(Bitmap b, float largeur) {
        int w = Math.round(Math.max(120, Math.min(620, largeur))), h = w * 3 / 2;
        Bitmap s = Bitmap.createBitmap(w, h, Bitmap.Config.ARGB_8888);
        Paint p = new Paint(Paint.ANTI_ALIAS_FLAG | Paint.FILTER_BITMAP_FLAG);
        if (b == null) p.setShader(new LinearGradient(0, 0, 0, h, 0xFF520D12, 0xFF09090A, Shader.TileMode.CLAMP));
        else {
            BitmapShader f = new BitmapShader(b, Shader.TileMode.CLAMP, Shader.TileMode.CLAMP);
            Matrix m = new Matrix();
            m.setScale(w / (float) b.getWidth(), h / (float) b.getHeight());
            f.setLocalMatrix(m);
            p.setShader(f);
        }
        float r = w * 0.055f;
        new Canvas(s).drawRoundRect(new RectF(0, 0, w, h), r, r, p);
        return s;
    }
}
