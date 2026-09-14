package com.hmilab.android

import kotlin.math.max
import kotlin.math.min

data class Snapshot(
    val price: Double,
    val prevClose: Double,
    val sessionLow: Double,
    val sessionHigh: Double,
    val executionStrength: Double?,
    val programNetShares: Double?,
    val bidTotal: Double?,
    val askTotal: Double?,
    val recentLow: Double? = null,
    val breakoutVolume: Double? = null
)

data class Analysis(
    val state: String,
    val levelState: String,
    val dayChangePct: Double,
    val reboundPct: Double,
    val confirmation: Double,
    val orderbookImbalance: Double?,
    val vpe: Double?,
    val divergence: Boolean,
    val nextUp: Double?,
    val nextDown: Double?
)

object Engine {
    private fun clip01(x: Double) = min(1.0, max(0.0, x))
    private fun pct(a: Double, b: Double) = if (a == 0.0) Double.NaN else (b / a - 1.0) * 100.0
    private fun progress(price: Double, low: Double, high: Double) = if (high <= low) 0.5 else clip01((price-low)/(high-low))

    fun analyze(s: Snapshot): Analysis {
        val rebound = pct(s.sessionLow, s.price)
        val day = pct(s.prevClose, s.price)
        val position = progress(s.price, s.sessionLow, s.sessionHigh)
        val obi = if (s.bidTotal != null && s.askTotal != null && s.bidTotal + s.askTotal > 0)
            (s.bidTotal - s.askTotal) / (s.bidTotal + s.askTotal) else null
        val executionScore = s.executionStrength?.let { clip01((it - 60.0) / 45.0) } ?: 0.5
        val priceRepairScore = clip01(rebound / 3.5)
        val programScore = when {
            s.programNetShares == null -> 0.5
            s.programNetShares > 0 -> 0.65
            s.programNetShares < 0 -> 0.35
            else -> 0.5
        }
        val bookScore = obi?.let { clip01(0.5 + it) } ?: 0.5
        val confirmation = .38*priceRepairScore + .27*executionScore + .20*programScore + .15*bookScore
        val divergence = (s.executionStrength ?: 0.0) >= 84.0 && position < 0.50
        val state = when {
            confirmation >= .70 && !divergence -> "breakout-test"
            confirmation >= .56 -> "absorption-repair"
            confirmation >= .42 -> "neutral-repair"
            else -> "failure-risk"
        }
        val level = levelState(s.price, s.sessionLow)
        val vpe = if (s.recentLow != null && s.breakoutVolume != null && s.breakoutVolume > 0)
            (s.price - s.recentLow) / (s.breakoutVolume / 1000.0) else null
        return Analysis(state, level.first, day, rebound, confirmation, obi, vpe, divergence, level.second, level.third)
    }

    private fun levelState(price: Double, panicLow: Double): Triple<String, Double?, Double?> {
        val repair = 370000.0; val reclaim = 374500.0; val recovery = 378000.0
        val bossLow = 410000.0; val bossHigh = 430000.0; val reboundHigh = 453000.0
        return when {
            price < panicLow -> Triple("panic-break", panicLow, null)
            price < repair -> Triple("fragile-repair", repair, panicLow)
            price < reclaim -> Triple("repair", reclaim, repair)
            price < recovery -> Triple("reclaim-test", recovery, reclaim)
            price < bossLow -> Triple("recovery-zone", bossLow, recovery)
            price < bossHigh -> Triple("recent-toxic-cohort-boss-zone", bossHigh, bossLow)
            price < reboundHigh -> Triple("post-boss-transition", reboundHigh, bossHigh)
            else -> Triple("rebound-high-test", null, reboundHigh)
        }
    }
}
