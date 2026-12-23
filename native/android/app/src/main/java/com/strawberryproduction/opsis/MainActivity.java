package com.strawberryproduction.opsis;

import android.os.Bundle;
import com.getcapacitor.BridgeActivity;

public class MainActivity extends BridgeActivity {

    @Override
    public void onCreate(Bundle savedInstanceState) {
        registerPlugin(OpsisWidgetPlugin.class);
        super.onCreate(savedInstanceState);
    }

    /** à chaque ouverture de l'app, le widget revérifie l'histoire du jour */
    @Override
    public void onResume() {
        super.onResume();
        OpsisWidget.rafraichir(this);
    }
}
