package com.strawberryproduction.opsis;

import android.appwidget.AppWidgetManager;
import android.content.ComponentName;
import android.os.Build;
import com.getcapacitor.JSObject;
import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.CapacitorPlugin;

/** bouton « Ajouter à l'écran d'accueil » des réglages : Android demande confirmation puis pose le widget */
@CapacitorPlugin(name = "OpsisWidget")
public class OpsisWidgetPlugin extends Plugin {

    @PluginMethod
    public void ajouter(PluginCall call) {
        boolean ok = false;
        if (Build.VERSION.SDK_INT >= 26) {
            AppWidgetManager m = AppWidgetManager.getInstance(getContext());
            if (m.isRequestPinAppWidgetSupported()) ok = m.requestPinAppWidget(new ComponentName(getContext(), "mini".equals(call.getString("type")) ? OpsisMiniCover.class : OpsisWidget.class), null, null);
        }
        JSObject r = new JSObject();
        r.put("ok", ok);
        call.resolve(r);
    }
}
