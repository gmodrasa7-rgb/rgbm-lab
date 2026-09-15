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
import java.util.Calendar;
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

    // Wake-time anchored plan. If wake time moves ±1 hour, every event moves with it.
    // 06:00 example: 06:00 / 06:30 / 07:15 / 09:00 / 10:45 / 12:45 / 13:15 /
    // 14:15 / 16:00 / 17:15 / 18:45 / 19:15 / 20:15 / 21:00 / 21:30 / 22:00.
    private final Event[] events = new Event[]{
            new Event(0,   "기상 · 장 루틴", "Jarro-Dophilus EPS 1캡슐 + 필요한 만큼의 물. 억지로 많은 물을 마시지 않기"),
            new Event(30,  "ALA", "알파리포산 300 mg. 속이 불편하거나 어지러우면 공복 고집하지 않기"),
            new Event(75,  "단백질 1", "베지밀 고단백 플레인 2팩 + 오메가3 1캡슐"),
            new Event(180, "요거트 · 그린", "요거트 150 mL + Green Vibrance 1스쿱"),
            new Event(285, "단백질 2 · 비타민 C", "베지밀 2팩. 직후 비타민 C 약 250 mg(공복 금지)"),
            new Event(405, "프리바이오틱", "Nutricost 1/2스쿱부터 + 물 150~200 mL. 장이 편한 경우에만 1스쿱 검토"),
            new Event(435, "요거트", "요거트 150 mL"),
            new Event(495, "단백질 3 · 비타민 C", "베지밀 2팩. 직후 비타민 C 약 250 mg"),
            new Event(600, "수분 체크", "목마르거나 소변색이 진하면 물 약 150 mL. 맑은 소변이 계속되면 추가하지 않기"),
            new Event(675, "단백질 4", "베지밀 2팩"),
            new Event(765, "운동", "4층 계단 오르기 10회. 주 2~3일은 전신 저항운동도 추가"),
            new Event(795, "운동 후 수분", "갈증/땀에 맞춰 물 150~250 mL. 억지로 많이 마시지 않기"),
            new Event(855, "단백질 5 · 저녁 보충", "베지밀 2팩 + 오메가3 1캡슐 + 라이코펜 25 mg"),
            new Event(900, "요거트", "요거트 150 mL"),
            new Event(930, "취침 전", "목마를 때만 소량의 물. 대량 수분은 피하기"),
            new Event(960, "취침", "오늘 루틴 종료. 내일 기상 후 '오늘 시작'을 다시 눌러 실제 기상 시각에 맞추기")
    };

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        createChannel();
        requestNotificationsIfNeeded();
        buildUi();
        restoreState();
        scheduleWeeklyReview();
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
        subtitle.setText("신장 보호 → 근육 → 지방 감소 → 체력 → 목표체중 순으로 설계. 기상 시각을 기준으로 하루 전체 알림이 자동 이동합니다.");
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
        nutrition.setText("하루 추정치(확인된 라벨 기준): 약 1,285 kcal · 단백질 135.5 g · 지방 60 g · 탄수화물 97.5 g · 식이섬유 약 25 g(프리바이오틱 1스쿱일 때). 현재 82 kg 기준 단백질 약 1.65 g/kg.\n10팩은 단백질은 충분하지만 총열량은 여전히 낮습니다. 근력·체력 저하, 지속 피로, 빠른 체중감소가 나타나면 더 줄이지 말고 재평가하세요.");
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

        TextView gut = new TextView(this);
        gut.setText("장 최적화: 베지밀 10팩의 알룰로스 + 이눌린계 프리바이오틱 + Green Vibrance + Jarro + 요거트가 겹칩니다. 가스·복부팽만·묽은 변이 생기면 프리바이오틱을 먼저 1/2스쿱 이하로 낮추고, '균을 더 추가'하는 방향으로 대응하지 않습니다.");
        gut.setPadding(0, dp(6), 0, dp(12));
        root.addView(gut);

        TextView safety = new TextView(this);
        safety.setText("안전 게이트: 지속되는 어지럼/실신, 심계항진, 혼동, 반복 구토·설사, 소변이 현저히 줄거나 심한 갈증·다뇨가 생기면 루틴을 밀어붙이지 말고 의료 평가를 우선하세요. 신장 1순위라면 최신 eGFR·소변 ACR·BUN·Na/K/CO₂·Ca/P/Mg 확인이 보충제 미세조정보다 중요합니다.");
        safety.setPadding(0, dp(6), 0, dp(12));
        root.addView(safety);

        TextView weekly = new TextView(this);
        weekly.setText("매주 일요일 19시에는 앱이 로컬 주간점검 알림을 보냅니다: 7일 평균 체중, 허리둘레, 계단/근력, 장 상태, 갈증·소변, 피로를 확인합니다.");
        weekly.setPadding(0, dp(6), 0, dp(12));
        root.addView(weekly);

        scheduleBox = new LinearLayout(this);
        scheduleBox.setOrientation(LinearLayout.VERTICAL);
        root.addView(scheduleBox);

        setContentView(sv);
        refreshCounters();
        renderSchedule();
    }

    private void startToday(long now) {
        String today = dateKey(now);
        SharedPreferences sp = getSharedPreferences(PREFS, MODE_PRIVATE);
        String lastDay = sp.getString("counter_day", "");
        if (!today.equals(lastDay)) {
            waterMl = 0;
            vegPacks = 0;
        }
        anchorMillis = now;
        cancelAllDaily();
        for (int i = 0; i < events.length; i++) scheduleEvent(i, events[i], anchorMillis);
        sp.edit()
                .putLong("anchor", anchorMillis)
                .putString("counter_day", today)
                .putInt("water", waterMl)
                .putInt("veg", vegPacks)
                .apply();
        status.setText("오늘 알림 예약 완료 · 기상 기준 " + fmt(anchorMillis) + " · 총 " + events.length + "개");
        refreshCounters();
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

    private void scheduleWeeklyReview() {
        Calendar next = Calendar.getInstance();
        next.set(Calendar.DAY_OF_WEEK, Calendar.SUNDAY);
        next.set(Calendar.HOUR_OF_DAY, 19);
        next.set(Calendar.MINUTE, 0);
        next.set(Calendar.SECOND, 0);
        next.set(Calendar.MILLISECOND, 0);
        if (next.getTimeInMillis() <= System.currentTimeMillis()) next.add(Calendar.WEEK_OF_YEAR, 1);

        Intent i = new Intent(this, ReminderReceiver.class);
        i.putExtra("title", "주간 건강 루틴 점검");
        i.putExtra("text", "7일 평균 체중·허리둘레·계단/근력·배변/팽만·갈증/소변·피로를 확인하고 다음 주 강도를 조정하세요.");
        i.putExtra("id", 9000);
        PendingIntent pi = PendingIntent.getBroadcast(this, 9000, i, PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);
        AlarmManager am = (AlarmManager) getSystemService(ALARM_SERVICE);
        am.setInexactRepeating(AlarmManager.RTC_WAKEUP, next.getTimeInMillis(), AlarmManager.INTERVAL_DAY * 7, pi);
    }

    private void cancelAllDaily() {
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
        final String day = dateKey(anchorMillis > 0 ? anchorMillis : System.currentTimeMillis());
        final SharedPreferences sp = getSharedPreferences(PREFS, MODE_PRIVATE);
        for (int idx = 0; idx < events.length; idx++) {
            final int eventIndex = idx;
            Event e = events[idx];
            CheckBox cb = new CheckBox(this);
            String t = anchorMillis > 0 ? fmt(anchorMillis + e.offsetMin * 60_000L) : String.format(Locale.KOREA, "+%d분", e.offsetMin);
            cb.setText(t + "  " + e.title + "\n" + e.text);
            cb.setTextSize(15);
            cb.setPadding(0, dp(4), 0, dp(4));
            String key = "done_" + day + "_" + eventIndex;
            cb.setChecked(sp.getBoolean(key, false));
            cb.setOnCheckedChangeListener((buttonView, isChecked) -> sp.edit().putBoolean(key, isChecked).apply());
            scheduleBox.addView(cb);
        }
    }

    private void restoreState() {
        SharedPreferences sp = getSharedPreferences(PREFS, MODE_PRIVATE);
        anchorMillis = sp.getLong("anchor", 0L);
        waterMl = sp.getInt("water", 0);
        vegPacks = sp.getInt("veg", 0);
        String today = dateKey(System.currentTimeMillis());
        String counterDay = sp.getString("counter_day", "");
        if (!today.equals(counterDay)) {
            waterMl = 0;
            vegPacks = 0;
        }
        if (anchorMillis > 0) status.setText("마지막 시작 시각: " + fmt(anchorMillis) + " · 매일 기상 후 다시 시작 버튼을 누르세요.");
        else status.setText("아직 오늘 일정이 예약되지 않았습니다.");
        refreshCounters();
        renderSchedule();
    }

    private void saveCounters() {
        getSharedPreferences(PREFS, MODE_PRIVATE).edit()
                .putString("counter_day", dateKey(System.currentTimeMillis()))
                .putInt("water", waterMl)
                .putInt("veg", vegPacks)
                .apply();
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

    private String dateKey(long millis) {
        return new SimpleDateFormat("yyyyMMdd", Locale.KOREA).format(new Date(millis));
    }

    private int dp(int v) { return (int) (v * getResources().getDisplayMetrics().density); }
}
