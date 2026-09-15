package com.rgbmlab.healthroutine;

import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;

public class BootReceiver extends BroadcastReceiver {
    @Override
    public void onReceive(Context context, Intent intent) {
        // Day-scoped alarms are intentionally not restored after reboot.
        // The user presses "오늘 시작" after waking so reminders shift with the real wake time.
    }
}
