package com.rgbmlab.healthroutine;

import android.Manifest;
import android.app.Activity;
import android.app.AlarmManager;
import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.app.PendingIntent;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;
import android.content.pm.PackageManager;
import android.graphics.Typeface;
import android.os.Build;
import android.os.Bundle;
import android.widget.Button;
import android.widget.CheckBox;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.TextView;

import java.text.SimpleDateFormat;
import java.util.Date;
import java.util.Locale;

public class MainActivity extends Activity {
    private static final String PREFS = "routine_prefs";
    private LinearLayout scheduleBox;
    private TextView status;
    private TextView counters;
    private long anchorMillis = 0L;
    private int waterMl = 0;
    private int vegPacks = 0;

    static class Event {
        final int offsetMin;
        final String title;
        final String text;
        Event(int offsetMin, String title, String text) {
            this.offsetMin = offsetMin;
            this.title = title;
            this.text = text;
        }
    }

    private final Event[] events = new Event[]{
            new Event(0,   "기상 · 장 루틴", "Jarro-Dophilus EPS 1캡슐 + 물 약 100 mL"),
            new Event(30,  "ALA", "알파리포산 300 mg + 물 약 50 mL"),
            new Event(75,  "단백질 1", "베지밀 고단백 플레인 2팩을 15~20분에 걸쳐 + 오메가3 1캡슐"),
            new Event(120, "요거트 · 그린", "요거트 150 mL + Green Vibrance 1스쿱"),
            new Event(270, "단백질 2 · 비타민 C", "베지밀 2팩. 직후 비타민 C 약 250 mg(공복 금지)"),
            new Event(390, "프리바이오틱", "Nutricost 1/2스쿱부터 + 물 150~200 mL. 장이 편하면 1스쿱까지"),
            new Event(465, "단백질 3", "베지밀 2팩을 15~20분에 걸쳐"),
            new Event(510, "요거트", "요거트 150 mL"),
            new Event(660, "단백질 4", "베지밀 2팩을 15~20분에 걸쳐"),
            new Event(735, "운동", "4층 계단 오르기 10회. 주 2~3일은 전신 저항운동도 추가"),
            new Event(765, "운동 후 수분", "갈증/땀에 맞춰 물 150~250 mL. 억지로 많이 마시지 않기"),
            new Event(855, "단백질 5 · 저녁 보충", "베지밀 2팩 + 오메가3 1캡슐 + 라이코펜 25 mg"),
            new Event(900, "요거트", "요거트 150 mL"),
            new Event(945, "취침 전", "목마를 때만 물 약 100 mL. 대량 수분은 피하기"),
            new Event(960, "취침", "오늘 루틴 종료. 내일 기상하면 앱에서 '오늘 시작'을 다시 누르기")
    };

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        createChannel();
        requestNotificationsIfNeeded();
        buildUi();
        restoreState();
    }

    private void buildUi() {
        ScrollView sv = new ScrollView(this);
        LinearLayout root = new LinearLayout(this);
        root.setOrientation(LinearLayout.VERTICAL);
        int p = dp(16);
        root.setPadding(p, p, p, p);
        sv.addView(root);

        TextView title = new TextView(this);
        title.setText("10팩 건강 루틴");
        title.setTextSize(26);
        title.setTypeface(Typeface.DEFAULT_BOLD);
        root.addView(title);

        TextView subtitle = new TextView(this);
        subtitle.setText("기상 시각을 기준으로 하루 알림을 자동 이동합니다. 기본 설계: 베지밀 10팩/일, 2팩×5회.");
        subtitle.setTextSize(16);
        subtitle.setPadding(0, dp(8), 0, dp(12));
        root.addView(subtitle);

        Button start = new Button(this);
        start.setText("오늘 시작 — 지금을 기상 시각으로 설정");
        start.setOnClickListener(v -> startToday(System.currentTimeMillis()));
        root.addView(start);

        Button test = new Button(this);
        test.setText("알림 테스트");
        test.setOnClickListener(v -> sendTestNotification());
        root.addView(test);

        status = new TextView(this);
        status.setTextSize(16);
        status.setPadding(0, dp(12), 0, dp(8));
        root.addView(status);

        TextView nutrition = new TextView(this);
        nutrition.setText("하루 추정치(확인된 라벨 기준): 약 1,285 kcal · 단백질 135.5 g · 지방 60 g · 탄수화물 97.5 g · 식이섬유 25 g(프리바이오틱 1스쿱일 때) · 나트륨 약 2.28 g.\n현재 82 kg 기준 단백질 약 1.65 g/kg. 이 식단은 근육 '증가'보다 감량 중 제지방 보존에 더 유리한 구조입니다.");
        nutrition.setPadding(0, dp(8), 0, dp(12));
        root.addView(nutrition);

        LinearLayout buttons = new LinearLayout(this);
        buttons.setOrientation(LinearLayout.HORIZONTAL);
        Button w150 = new Button(this); w150.setText("물 +150"); w150.setOnClickListener(v -> { waterMl += 150; saveCounters(); refreshCounters(); });
        Button w200 = new Button(this); w200.setText("물 +200"); w200.setOnClickListener(v -> { waterMl += 200; saveCounters(); refreshCounters(); });
        Button veg = new Button(this); veg.setText("베지밀 +1"); veg.setOnClickListener(v -> { vegPacks += 1; saveCounters(); refreshCounters(); });
        buttons.addView(w150); buttons.addView(w200); buttons.addView(veg);
        root.addView(buttons);

        Button reset = new Button(this);
        reset.setText("오늘 카운터 초기화");
        reset.setOnClickListener(v -> { waterMl = 0; vegPacks = 0; saveCounters(); refreshCounters(); });
        root.addView(reset);

        counters = new TextView(this);
        counters.setTextSize(16);
        counters.setPadding(0, dp(8), 0, dp(12));
        root.addView(counters);

        TextView safety = new TextView(this);
        safety.setText("중요: 지속되는 어지럼/실신, 심계항진, 혼동, 반복 구토·설사, 소변이 현저히 줄거나 매우 심한 갈증·다뇨가 생기면 루틴을 밀어붙이지 말고 의료 평가를 우선하세요. 신장 1순위라면 최신 eGFR·소변 ACR·BUN·Na/K/CO₂·Ca/P/Mg를 확인하는 것이 보충제 미세조정보다 중요합니다.");
        safety.setPadding(0, dp(6), 0, dp(12));
        root.addView(safety);

        scheduleBox = new LinearLayout(this);
        scheduleBox.setOrientation(LinearLayout.VERTICAL);
        root.addView(scheduleBox);

        setContentView(sv);
        refreshCounters();
        renderSchedule();
    }

    private void startToday(long now) {
        anchorMillis = now;
        cancelAll();
        for (int i = 0; i < events.length; i++) scheduleEvent(i, events[i], anchorMillis);
        getSharedPreferences(PREFS, MODE_PRIVATE).edit().putLong("anchor", anchorMillis).apply();
        status.setText("오늘 알림 예약 완료 · 기상 기준 " + fmt(anchorMillis) + " · 총 " + events.length + "개");
        renderSchedule();
    }

    private void scheduleEvent(int index, Event e, long anchor) {
        long trigger = anchor + e.offsetMin * 60_000L;
        AlarmManager am = (AlarmManager) getSystemService(ALARM_SERVICE);
        Intent i = new Intent(this, ReminderReceiver.class);
        i.putExtra("title", e.title);
        i.putExtra("text", e.text);
        i.putExtra("id", 1000 + index);
        PendingIntent pi = PendingIntent.getBroadcast(this, 1000 + index, i, PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);
        am.setWindow(AlarmManager.RTC_WAKEUP, trigger, 5 * 60_000L, pi);
    }

    private void cancelAll() {
        AlarmManager am = (AlarmManager) getSystemService(ALARM_SERVICE);
        for (int i = 0; i < events.length; i++) {
            Intent in = new Intent(this, ReminderReceiver.class);
            PendingIntent pi = PendingIntent.getBroadcast(this, 1000 + i, in, PendingIntent.FLAG_NO_CREATE | PendingIntent.FLAG_IMMUTABLE);
            if (pi != null) am.cancel(pi);
        }
    }

    private void renderSchedule() {
        if (scheduleBox == null) return;
        scheduleBox.removeAllViews();
        TextView h = new TextView(this);
        h.setText("오늘 일정"); h.setTextSize(20); h.setTypeface(Typeface.DEFAULT_BOLD);
        scheduleBox.addView(h);
        for (Event e : events) {
            CheckBox cb = new CheckBox(this);
            String t = anchorMillis > 0 ? fmt(anchorMillis + e.offsetMin * 60_000L) : String.format(Locale.KOREA, "+%d분", e.offsetMin);
            cb.setText(t + "  " + e.title + "\n" + e.text);
            cb.setTextSize(15);
            cb.setPadding(0, dp(4), 0, dp(4));
            scheduleBox.addView(cb);
        }
    }

    private void restoreState() {
        SharedPreferences sp = getSharedPreferences(PREFS, MODE_PRIVATE);
        anchorMillis = sp.getLong("anchor", 0L);
        waterMl = sp.getInt("water", 0);
        vegPacks = sp.getInt("veg", 0);
        if (anchorMillis > 0) status.setText("마지막 시작 시각: " + fmt(anchorMillis) + " · 매일 기상 후 다시 시작 버튼을 누르세요.");
        else status.setText("아직 오늘 일정이 예약되지 않았습니다.");
        refreshCounters();
        renderSchedule();
    }

    private void saveCounters() {
        getSharedPreferences(PREFS, MODE_PRIVATE).edit().putInt("water", waterMl).putInt("veg", vegPacks).apply();
    }

    private void refreshCounters() {
        if (counters != null) counters.setText("오늘 기록 · 맹물 " + waterMl + " mL · 베지밀 " + vegPacks + "/10팩");
    }

    private void createChannel() {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            NotificationManager nm = (NotificationManager) getSystemService(Context.NOTIFICATION_SERVICE);
            NotificationChannel ch = new NotificationChannel(ReminderReceiver.CHANNEL_ID, "건강 루틴 알림", NotificationManager.IMPORTANCE_HIGH);
            ch.setDescription("섭취·운동 일정 알림");
            nm.createNotificationChannel(ch);
        }
    }

    private void requestNotificationsIfNeeded() {
        if (Build.VERSION.SDK_INT >= 33 && checkSelfPermission(Manifest.permission.POST_NOTIFICATIONS) != PackageManager.PERMISSION_GRANTED) {
            requestPermissions(new String[]{Manifest.permission.POST_NOTIFICATIONS}, 100);
        }
    }

    private void sendTestNotification() {
        Intent i = new Intent(this, ReminderReceiver.class);
        i.putExtra("title", "알림 테스트");
        i.putExtra("text", "10팩 건강 루틴 알림이 정상 작동합니다.");
        i.putExtra("id", 999);
        sendBroadcast(i);
    }

    private String fmt(long millis) {
        return new SimpleDateFormat("HH:mm", Locale.KOREA).format(new Date(millis));
    }

    private int dp(int v) { return (int) (v * getResources().getDisplayMetrics().density); }
}
