package com.strawberryproduction.opsis;

import com.getcapacitor.BridgeActivity;

public class MainActivity extends BridgeActivity {

    /** à chaque ouverture de l'app, le widget revérifie l'histoire du jour */
    @Override
    public void onResume() {
        super.onResume();
        OpsisWidget.rafraichir(this);
    }
}
