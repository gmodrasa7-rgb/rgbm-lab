package com.hmilab.android

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import java.util.Locale

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContent { MaterialTheme { HMILabScreen() } }
    }
}

@Composable
fun HMILabScreen() {
    var price by remember { mutableStateOf("373500") }
    var prev by remember { mutableStateOf("382500") }
    var low by remember { mutableStateOf("365500") }
    var high by remember { mutableStateOf("381500") }
    var strength by remember { mutableStateOf("84.41") }
    var program by remember { mutableStateOf("657") }
    var bid by remember { mutableStateOf("26570") }
    var ask by remember { mutableStateOf("9026") }
    var recentLow by remember { mutableStateOf("371000") }
    var breakoutVol by remember { mutableStateOf("6000") }
    var result by remember { mutableStateOf<Analysis?>(null) }

    fun d(v:String) = v.replace(",","").toDoubleOrNull()
    fun analyze() {
        val p=d(price) ?: return; val pc=d(prev) ?: return; val lo=d(low) ?: return; val hi=d(high) ?: return
        result = Engine.analyze(Snapshot(p,pc,lo,hi,d(strength),d(program),d(bid),d(ask),d(recentLow),d(breakoutVol)))
    }

    Column(Modifier.fillMaxSize().padding(16.dp).verticalScroll(rememberScrollState())) {
        Text("Hyundai Intelligence Lab", style=MaterialTheme.typography.headlineSmall)
        Text("005380 · Ruin-first intraday analyzer", style=MaterialTheme.typography.bodyMedium)
        Spacer(Modifier.height(16.dp))
        val fields = listOf(
            "현재가" to (price to {v:String->price=v}), "전일종가" to (prev to {v:String->prev=v}),
            "장중저가" to (low to {v:String->low=v}), "장중고가" to (high to {v:String->high=v}),
            "체결강도" to (strength to {v:String->strength=v}), "프로그램 순매수(주)" to (program to {v:String->program=v}),
            "매수잔량" to (bid to {v:String->bid=v}), "매도잔량" to (ask to {v:String->ask=v}),
            "최근 돌파기준 저가" to (recentLow to {v:String->recentLow=v}), "돌파 거래량" to (breakoutVol to {v:String->breakoutVol=v})
        )
        fields.forEach { (label, pair) ->
            OutlinedTextField(value=pair.first, onValueChange=pair.second, label={Text(label)}, modifier=Modifier.fillMaxWidth())
            Spacer(Modifier.height(8.dp))
        }
        Button(onClick={ analyze() }, modifier=Modifier.fillMaxWidth()) { Text("분석") }
        Spacer(Modifier.height(16.dp))
        result?.let { r ->
            Card(Modifier.fillMaxWidth()) {
                Column(Modifier.padding(16.dp)) {
                    Text("상태: ${r.state}", style=MaterialTheme.typography.titleMedium)
                    Text("레벨: ${r.levelState}")
                    Text(String.format(Locale.US,"당일 %.2f%% · 저점반등 %.2f%%",r.dayChangePct,r.reboundPct))
                    Text(String.format(Locale.US,"확인점수 %.1f/100",r.confirmation*100))
                    r.orderbookImbalance?.let { Text(String.format(Locale.US,"호가 불균형 %.1f%%",it*100)) }
                    r.vpe?.let { Text(String.format(Locale.US,"VPE %.1f원 / 1,000주",it)) }
                    if (r.divergence) Text("⚠ 체결강도-가격 divergence 경고")
                    Text("다음 상단: ${r.nextUp?.toInt() ?: "-"} · 하단: ${r.nextDown?.toInt() ?: "-"}")
                }
            }
        }
        Spacer(Modifier.height(20.dp))
        Text("주의: 분석 보조도구이며 자동 주문을 하지 않습니다.", style=MaterialTheme.typography.bodySmall)
    }
}
