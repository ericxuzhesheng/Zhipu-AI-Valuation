from __future__ import annotations

import unittest
from unittest.mock import patch
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import event_panel
import rebuild_outputs
import fetch_latest_data
import anthropic_ipo_crosscheck


class MarketDataTests(unittest.TestCase):
    def test_yahoo_bar_dates_and_returns(self) -> None:
        columns = ['ts_code', 'trade_date', 'open', 'high', 'low', 'close',
                   'pre_close', 'change', 'pct_chg', 'vol', 'amount']
        existing = pd.DataFrame([['02513.HK', '20261014', 605.5, 606.5, 566, 572,
                                  601, -29, -4.825, 3871717, 0]], columns=columns)
        dates = ['2026-10-14', '2026-10-15', '2026-10-16', '2026-10-17']
        payload = {'chart': {'result': [{
            'timestamp': [int(pd.Timestamp(d, tz='UTC').timestamp()) for d in dates],
            'indicators': {'quote': [{'open': [605.5, 535, 529, 0],
                                     'high': [606.5, 544.5, 541.5, 0],
                                     'low': [566, 504.5, 513.5, 0],
                                     'close': [572, 513.5, 518, 0],
                                     'volume': [3871717, 6669040, 3446822, 0]}]}}]}}
        with patch.object(fetch_latest_data, 'request_json', return_value=payload) as request:
            result = fetch_latest_data.fetch_yahoo(existing, 'hk02513', '20261015', '20261016')
        self.assertIn('/2513.HK', request.call_args.args[0])
        self.assertEqual(result.trade_date.tolist(), ['20261015', '20261016'])
        self.assertEqual(result.pre_close.tolist(), [572, 513.5])
        self.assertAlmostEqual(result.iloc[0].pct_chg, (513.5 / 572 - 1) * 100)
        self.assertAlmostEqual(result.iloc[1].amount, 518 * 3446822)


class EventPanelTests(unittest.TestCase):
    def test_october_supplement_preserves_incomplete_and_after_close_windows(self) -> None:
        panel = pd.read_csv(ROOT / 'eventstudy/october_window_update.csv').set_index('event')
        self.assertTrue(panel.data_cutoff.eq('2026-12-24').all())
        flash = panel.loc['M3.1 Flash general availability']
        self.assertEqual(flash.day0, '2026-10-20')
        self.assertEqual(flash.reaction_days, 2)
        self.assertEqual(flash.drift_days, 9)
        self.assertTrue(flash.drift_full)
        self.assertEqual(panel.loc['Code Mini App'].drift_days, 9)
        self.assertTrue(panel.loc['Code Mini App'].drift_full)
        after_close = panel.loc['Technology export registration after close']
        self.assertEqual(after_close.day0, '2026-10-26')
        self.assertTrue(after_close.included)
        self.assertEqual(after_close.reaction_days, 2)
        self.assertEqual(after_close.drift_days, 9)
        self.assertTrue(after_close.drift_full)
        newest = panel.loc['ZCode v3.17.2']
        self.assertEqual(newest.drift_days, 9)
        self.assertTrue(newest.drift_full)
        release = panel.loc['ZCode v3.18.2']
        self.assertEqual(release.reaction_days, 2)
        self.assertTrue(release.reaction_full)
        self.assertEqual(release.drift_days, 9)
        self.assertTrue(release.drift_full)
        buyback = panel.loc['H-share repurchase intention after close']
        self.assertEqual(buyback.day0, '2026-11-11')
        self.assertEqual(buyback.drift_days, 9)
        egm = panel.loc['Related-party EGM results after close']
        self.assertEqual(egm.day0, '2026-11-16')
        self.assertEqual(egm.drift_days, 9)
        self.assertTrue(egm.drift_full)
        glm54 = panel.loc['GLM-5.4 Coding Plan availability']
        self.assertEqual(glm54.drift_days, 9)
        self.assertTrue(glm54.drift_full)
        wenge = panel.loc['Proposed H-share buyback after close']
        self.assertEqual(wenge.day0, '2026-11-27')
        self.assertEqual(wenge.reaction_days, 2)
        self.assertTrue(wenge.reaction_full)
        self.assertEqual(wenge.drift_days, 9)
        circular = panel.loc['Issue mandate and EGM circular after close']
        self.assertEqual(circular.day0, '2026-12-01')
        self.assertEqual(circular.drift_days, 9)
        m4 = panel.loc['M4 availability']
        self.assertEqual(m4.reaction_days, 2)
        self.assertTrue(m4.reaction_full)
        self.assertEqual(m4.drift_days, 9)
        mflashkv = panel.loc['MFlashKV source release']
        self.assertEqual(mflashkv.day0, '2026-12-07')
        self.assertEqual(mflashkv.reaction_days, 2)
        self.assertEqual(mflashkv.drift_days, 9)
        self.assertTrue(mflashkv.drift_full)
        for label in ('M4 US hosting after close', 'Repurchase and issuance mandates approved after close'):
            after_close = panel.loc[label]
            self.assertEqual(after_close.day0, '2026-12-18')
            self.assertTrue(after_close.reaction_full)
            self.assertEqual(after_close.drift_days, 3)
            self.assertFalse(after_close.drift_full)
        awards = panel.loc['December share awards after close']
        self.assertEqual(awards.day0, '2026-12-21')
        self.assertTrue(awards.included)
        self.assertEqual(awards.reaction_days, 2)
        self.assertEqual(awards.drift_days, 2)
        self.assertEqual(panel.loc['M4 EDA partnerships'].drift_days, 1)
        weights = panel.loc['GLM-5.4 weights after close']
        self.assertEqual(weights.day0, '2026-12-24')
        self.assertEqual(weights.reaction_days, 1)
        self.assertFalse(weights.reaction_full)
        self.assertEqual(weights.drift_days, 0)
        self.assertTrue(pd.isna(weights.drift_peer))

    def test_event_catalog_input_drives_panel(self) -> None:
        events = event_panel.load_panel_events()
        self.assertEqual(len(events), 62)
        panel = event_panel.event_panel_rows(events)
        self.assertEqual(len(panel), 62)
        self.assertEqual(int(panel["included"].sum()), 29)
        zcode = panel.loc[panel["event"] == "ZCode IDE"].iloc[0]
        self.assertFalse(bool(zcode["included"]))
        self.assertIn("outside the core foundation-model capability event set", zcode["exclusion_reason"])
        tech100 = panel.loc[panel["event"] == "HKEX Tech 100 insight"].iloc[0]
        self.assertTrue(bool(tech100["included"]))
        glm5v = panel.loc[panel["event"] == "GLM-5V-Turbo"].iloc[0]
        self.assertFalse(bool(glm5v["included"]))
        self.assertIn("overlaps GLM-5.1", glm5v["exclusion_reason"])
        glm53 = panel.loc[panel["event"] == "GLM-5.3"].iloc[0]
        self.assertTrue(bool(glm53["included"]))
        glm53flash = panel.loc[panel["event"] == "GLM-5.3-Flash"].iloc[0]
        self.assertFalse(bool(glm53flash["included"]))
        self.assertIn("insufficient post-event window", glm53flash["exclusion_reason"])
        interim = panel.loc[
            (panel["company"] == "Zhipu") & (panel["event"] == "2026 H1 results announcement")
        ].iloc[0]
        self.assertFalse(bool(interim["included"]))
        self.assertIn("same-day return predates disclosure", interim["exclusion_reason"])
        minimax_m25 = panel.loc[(panel["company"] == "MiniMax") & (panel["event"] == "M2.5")].iloc[0]
        self.assertTrue(bool(minimax_m25["included"]))
        self.assertAlmostEqual(float(minimax_m25["react_mean"]), 24.20)
        self.assertAlmostEqual(float(minimax_m25["drift_mean"]), -2.09)
        minimax_h3 = panel.loc[(panel["company"] == "MiniMax") & (panel["event"] == "H3")].iloc[0]
        self.assertFalse(bool(minimax_h3["included"]))
        self.assertIn("outside the text-agent capability peer set", minimax_h3["exclusion_reason"])
        minimax_interim = panel.loc[
            (panel["company"] == "MiniMax") & (panel["event"] == "2026 H1 results announcement")
        ].iloc[0]
        self.assertFalse(bool(minimax_interim["included"]))
        self.assertIn("next trading day after disclosure", minimax_interim["exclusion_reason"])
        openai_proxy = panel.loc[panel["event"] == "GPT-5.6 proxy"].iloc[0]
        self.assertFalse(bool(openai_proxy["included"]))
        self.assertIn("not the model issuer", openai_proxy["exclusion_reason"])
        msci = panel.loc[panel["event"] == "MSCI Emerging Markets inclusion rebalance"].iloc[0]
        self.assertFalse(bool(msci["included"]))
        self.assertIn("closing-auction flows", msci["exclusion_reason"])

        generated_catalog = pd.read_csv(ROOT / "eventstudy" / "event_catalog.csv")
        self.assertEqual(len(generated_catalog), len(events))

    def test_first_capability_event_car_is_stable(self) -> None:
        first_event = event_panel.load_panel_events()[0]
        result = event_panel.compute_event_window_cars(first_event)
        self.assertTrue(result["included"])
        self.assertAlmostEqual(result["react_mean"], 22.48)
        self.assertAlmostEqual(result["drift_mean"], 24.72)
        self.assertAlmostEqual(result["react_peer"], 17.19)

    def test_panel_summary_has_expected_total_row(self) -> None:
        panel = event_panel.event_panel_rows(event_panel.load_panel_events())
        included = panel[panel["included"] == True]
        summary = event_panel.summarize_event_panel(included)
        total = summary.loc[summary["event_type"] == "ALL_INCLUDED"].iloc[0]
        self.assertEqual(int(total["n_events"]), 29)
        self.assertAlmostEqual(float(total["mean_reaction_car_pct"]), 3.87)
        self.assertAlmostEqual(float(total["mean_drift_car_pct"]), -2.28)
        large_tech = summary.loc[summary["event_type"] == "large_tech_peer"].iloc[0]
        self.assertEqual(int(large_tech["n_events"]), 16)
        self.assertAlmostEqual(float(large_tech["mean_reaction_car_pct"]), 2.32)
        self.assertAlmostEqual(float(large_tech["mean_drift_car_pct"]), -3.04)
        self.assertEqual(int(large_tech["full_drift_windows"]), 16)


class ValuationTests(unittest.TestCase):
    def test_anthropic_latest_disclosures_and_historical_benchmark(self) -> None:
        _, latest = anthropic_ipo_crosscheck.calculate()
        _, historical = anthropic_ipo_crosscheck.calculate(ipo_benchmark=2000)
        self.assertEqual(latest['Information cutoff'], '2026-12-25 (Beijing time)')
        self.assertEqual(latest['Reported IPO equity benchmark (USD bn)'], 1500)
        self.assertAlmostEqual(latest['Reported Q1-Q3 revenue (USD bn)'], 33.242)
        self.assertAlmostEqual(latest['Q4 revenue required for annual anchor (USD bn)'], 30.758)
        self.assertAlmostEqual(latest['DCF EV (USD bn)'], historical['DCF EV (USD bn)'])
        self.assertLess(latest['Required terminal EBIT margin at benchmark'],
                        historical['Required terminal EBIT margin at benchmark'])

    def test_s1_actuals_and_conditional_cash_bridge_reconcile(self) -> None:
        financials = anthropic_ipo_crosscheck.S1_FINANCIALS
        self.assertAlmostEqual(financials.loc['Q1 2026','revenue_usdbn'] +
                               financials.loc['Q2 2026','revenue_usdbn'],
                               financials.loc['H1 2026','revenue_usdbn'])
        self.assertAlmostEqual(financials.loc['Q1 2026','operating_income_usdbn'] +
                               financials.loc['Q2 2026','operating_income_usdbn'], -0.693)
        self.assertIn('S-1/A', anthropic_ipo_crosscheck.DISCLOSURES.loc['Q3 revenue','classification'])
        self.assertAlmostEqual(financials.loc['9M 2026','revenue_usdbn'], financials.loc['H1 2026','revenue_usdbn'] + financials.loc['Q3 2026','revenue_usdbn'])
        bridges = anthropic_ipo_crosscheck.historical_cash_bridge()
        self.assertAlmostEqual(bridges.iloc[0].net_cash_proxy_usdbn, 95.562+36.283-1.674-6.203)
        self.assertAlmostEqual(bridges.iloc[1].net_cash_proxy_usdbn-bridges.iloc[0].net_cash_proxy_usdbn, 6.203)
        _, base = anthropic_ipo_crosscheck.calculate()
        _, funded = anthropic_ipo_crosscheck.calculate(net_cash_adjustment=125.005)
        self.assertAlmostEqual(base['DCF EV (USD bn)'], funded['DCF EV (USD bn)'])
        self.assertAlmostEqual(funded['DCF equity value (USD bn)']-base['DCF equity value (USD bn)'], 125.005)
        self.assertLess(funded['Required terminal EBIT margin at benchmark'], base['Required terminal EBIT margin at benchmark'])

    def test_base_case_includes_completed_september_financing(self) -> None:
        result = rebuild_outputs.project_scenario(rebuild_outputs.SCENARIOS[1])
        # Cash financing changes equity, not the operating enterprise value.
        self.assertAlmostEqual(result["enterprise_value"], 54.794031, places=5)
        self.assertAlmostEqual(rebuild_outputs.SHARES_M, 487.58809, places=5)
        self.assertAlmostEqual(rebuild_outputs.NET_CASH_USDM, 6292.850241, places=5)
        self.assertAlmostEqual(result["per_share_hkd"], 101.5, places=1)

    def test_interim_cash_flow_and_restricted_cash_reconcile(self) -> None:
        financials = pd.read_csv(ROOT / 'data' / 'zhipu_financials_input.csv').set_index('period')
        h1 = financials.loc['H1 2026']
        self.assertAlmostEqual(h1['cash_rmbm'] - h1['restricted_cash_rmbm'], h1['cash_equivalents_rmbm'], places=6)
        closing = 2254.920 + h1['operating_cash_flow_rmbm'] + h1['investing_cash_flow_rmbm'] + h1['financing_cash_flow_rmbm'] + h1['fx_effect_rmbm']
        self.assertAlmostEqual(closing, h1['cash_equivalents_rmbm'], places=6)
        self.assertAlmostEqual(rebuild_outputs.H1_OPERATING_CASH_FLOW_RMBM, h1['operating_cash_flow_rmbm'], places=6)

    def test_valuation_comps_are_built_from_input(self) -> None:
        comps = rebuild_outputs.build_valuation_comps()
        input_path = ROOT / "data" / "valuation_comps_input.csv"
        self.assertTrue(input_path.exists())

        inputs = pd.read_csv(input_path, keep_default_na=False)
        self.assertNotIn("multiple_x", inputs.columns)
        self.assertGreaterEqual(len(comps), 10)

        expected = comps["equity_value_bn"] / comps["revenue_bn"]
        self.assertTrue(((comps["multiple_x"] - expected).abs() <= 0.051).all())
        included = comps.loc[comps["include_in_private_range"] == 1]
        self.assertEqual(set(included["company"]), {"OpenAI", "Anthropic", "Mistral"})
        self.assertAlmostEqual(float(included["multiple_x"].min()), 20.5, delta=0.15)
        self.assertAlmostEqual(float(included["multiple_x"].median()), 34.1, delta=0.15)
        self.assertAlmostEqual(float(included["multiple_x"].max()), 39.0, delta=0.15)

        minimax = comps.loc[comps["company"] == "MiniMax", "multiple_x"].iloc[0]
        minimax_input = inputs.loc[inputs.company.eq('MiniMax')].iloc[0]
        self.assertAlmostEqual(float(minimax), float(minimax_input.equity_value_bn) / float(minimax_input.revenue_bn), delta=0.051)

        zhipu = comps.loc[comps["company"] == "Zhipu", "multiple_x"].iloc[0]
        self.assertAlmostEqual(float(zhipu), rebuild_outputs.MARKET.revenue_multiple, delta=0.051)
        self.assertEqual(
            comps.loc[comps["company"] == "Zhipu", "revenue_basis"].iloc[0],
            "LTM through 2026H1",
        )


if __name__ == "__main__":
    unittest.main()
