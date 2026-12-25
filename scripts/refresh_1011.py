"""Rebuild the latest Hong Kong valuation snapshot, retaining the fixed August event cohort."""
from pathlib import Path
import json
import pandas as pd
import rebuild_outputs as r
import comps_beta_and_reverse_dcf as reverse
import event_panel

ROOT = Path(__file__).resolve().parents[1]
DATE = r.MARKET.date.strftime('%Y-%m-%d')
CUTOFF = int(r.MARKET.date.strftime('%Y%m%d'))

def main():
    path = ROOT / 'data/valuation_comps_input.csv'
    comps = pd.read_csv(path, keep_default_na=False)
    manifest = ROOT / 'data' / f'market_refresh_{DATE}.csv'
    source_urls = pd.read_csv(manifest).set_index('file').get('source_url', {}) if manifest.exists() else {}
    comps['equity_value_bn'] = pd.to_numeric(comps['equity_value_bn'], errors='coerce')
    shares = pd.read_csv(ROOT / 'data/listed_share_counts.csv').set_index('company')
    for company, filename in [('MiniMax','MiniMax_daily.csv'), ('Wenge AI','WengeAI_daily.csv')]:
        prices = pd.read_csv(ROOT / 'data' / filename).set_index('trade_date')
        mask = comps.company.eq(company)
        old_date = int(comps.loc[mask,'valuation_date'].iloc[0].replace('-',''))
        comps.loc[mask,'equity_value_bn'] *= float(prices.loc[CUTOFF,'close']) / float(prices.loc[old_date,'close'])
        comps.loc[mask,'valuation_date'] = DATE
        symbol = {'MiniMax':'0100.HK', 'Wenge AI':'1956.HK'}[company]
        comps.loc[mask,'valuation_source_url'] = source_urls.get(filename, f'https://query1.finance.yahoo.com/v8/finance/chart/{symbol}')
        comps.loc[mask,'comparability_note'] = comps.loc[mask,'comparability_note'].str.split(' Price refreshed').str[0] + f' Price refreshed to {DATE}; share-count and FX basis carried forward from 2026-08-31.'
        if company == 'MiniMax':
            disclosure = shares.loc[company]
            comps.loc[mask, 'equity_value_bn'] = float(prices.loc[CUTOFF, 'close']) * disclosure.issued_shares / r.USD_HKD / 1e9
            comps.loc[mask, 'comparability_note'] = f'Closest listed foundation-model peer. Price refreshed to {DATE}; {disclosure.issued_shares} issued shares at {disclosure.balance_date}; HKD/USD assumption {r.USD_HKD}. Share source: {disclosure.source_url}'
        elif company == 'Wenge AI' and company in shares.index:
            disclosure = shares.loc[company]
            comps.loc[mask, 'equity_value_bn'] = float(prices.loc[CUTOFF, 'close']) * disclosure.issued_shares * r.USD_CNY / r.USD_HKD / 1e9
            comps.loc[mask, 'comparability_note'] = f'Contextual decision-intelligence peer. Price refreshed to {DATE}; {disclosure.issued_shares} issued H shares at {disclosure.balance_date}; unchanged model FX. Share source: {disclosure.source_url}'
    bridge = pd.read_csv(ROOT/'data/comps_price_bridge.csv')
    for company, rows in bridge.groupby('company'):
        mask = comps.company.eq(company)
        old_date = comps.loc[mask,'valuation_date'].iloc[0]
        prices = rows.set_index('trade_date').close
        peer_date = rows.trade_date.max()
        comps.loc[mask,'equity_value_bn'] *= float(prices.loc[peer_date]) / float(prices.loc[old_date])
        comps.loc[mask,'valuation_date'] = peer_date
        comps.loc[mask,'valuation_source_url'] = rows.loc[rows.trade_date.eq(peer_date), 'source_url'].iloc[0]
        comps.loc[mask,'comparability_note'] = comps.loc[mask,'comparability_note'].str.split(' Price refreshed').str[0] + f' Price refreshed to {peer_date}; August share-count and FX basis retained, not a newly verified market capitalization.'
    comps.loc[comps.company.eq('Zhipu'),'valuation_date'] = DATE
    comps.loc[comps.company.eq('Zhipu'),'valuation_source_url'] = source_urls.get(
        'Zhipu_KnowledgeAtlas_daily.csv', 'https://query1.finance.yahoo.com/v8/finance/chart/2513.HK')
    comps.to_csv(path,index=False)
    r.write_price_summary_csv()
    r.write_valuation_summary_csv()
    comps = r.build_valuation_comps()
    r.write_valuation_comps_csv(comps)
    r.write_football_field(comps)
    r.write_comps_chart(comps)
    r.write_price_paths()
    r.write_daily_returns()
    reverse.main()
    events = [event_panel.PanelEvent(company,ticker,name,day0,kind,
        'dated disclosures; first subsequent session; overlapping news',filename,peer)
        for company,ticker,name,day0,kind,filename,peer in [
        ('Zhipu','02513.HK','ZCode evening response / public source','2026-09-21','product_trust','Zhipu_KnowledgeAtlas_daily.csv','MiniMax_daily.csv'),
        ('MiniMax','00100.HK','Code CLI evening release','2026-09-21','developer_tool','MiniMax_daily.csv','Zhipu_KnowledgeAtlas_daily.csv'),
        ('Zhipu','02513.HK','Formal interim report','2026-09-25','financial_disclosure','Zhipu_KnowledgeAtlas_daily.csv','MiniMax_daily.csv'),
        ('MiniMax','00100.HK','M3.1-Flash-Preview availability','2026-09-28','capability_preview','MiniMax_daily.csv','Zhipu_KnowledgeAtlas_daily.csv'),
        ('Zhipu','02513.HK','September share awards','2026-10-02','share_award','Zhipu_KnowledgeAtlas_daily.csv','MiniMax_daily.csv'),
        ('MiniMax','00100.HK','M3.1 Flash general availability','2026-10-20','capability_release','MiniMax_daily.csv','Zhipu_KnowledgeAtlas_daily.csv'),
        ('Zhipu','02513.HK','ZCode v3.16.2','2026-10-20','developer_tool','Zhipu_KnowledgeAtlas_daily.csv','MiniMax_daily.csv'),
        ('MiniMax','00100.HK','Code Mini App','2026-10-22','developer_tool','MiniMax_daily.csv','Zhipu_KnowledgeAtlas_daily.csv'),
        ('Zhipu','02513.HK','ZCode v3.16.3','2026-10-23','developer_tool','Zhipu_KnowledgeAtlas_daily.csv','MiniMax_daily.csv'),
        ('MiniMax','00100.HK','Technology export registration after close','2026-10-26','regulatory_disclosure','MiniMax_daily.csv','Zhipu_KnowledgeAtlas_daily.csv'),
        ('Zhipu','02513.HK','ZCode v3.17.2','2026-11-03','developer_tool','Zhipu_KnowledgeAtlas_daily.csv','MiniMax_daily.csv'),
        ('Zhipu','02513.HK','H-share repurchase intention after close','2026-11-11','capital_allocation','Zhipu_KnowledgeAtlas_daily.csv','MiniMax_daily.csv'),
        ('MiniMax','00100.HK','H3-Image release','2026-11-11','image_release','MiniMax_daily.csv','Zhipu_KnowledgeAtlas_daily.csv'),
        ('Zhipu','02513.HK','ZCode v3.18.2','2026-11-13','developer_tool','Zhipu_KnowledgeAtlas_daily.csv','MiniMax_daily.csv'),
        ('Zhipu','02513.HK','Related-party EGM results after close','2026-11-16','governance_disclosure','Zhipu_KnowledgeAtlas_daily.csv','MiniMax_daily.csv'),
        ('Zhipu','02513.HK','GLM-5.4 Coding Plan availability','2026-11-23','capability_release','Zhipu_KnowledgeAtlas_daily.csv','MiniMax_daily.csv'),
        ('Wenge AI','01956.HK','Proposed H-share buyback after close','2026-11-27','capital_allocation','WengeAI_daily.csv','Zhipu_KnowledgeAtlas_daily.csv'),
        ('Wenge AI','01956.HK','Issue mandate and EGM circular after close','2026-12-01','capital_allocation','WengeAI_daily.csv','Zhipu_KnowledgeAtlas_daily.csv'),
        ('Zhipu','02513.HK','GLM-5.4 public API','2026-12-02','api_release','Zhipu_KnowledgeAtlas_daily.csv','MiniMax_daily.csv'),
        ('Zhipu','02513.HK','GLM-5.4 in AutoClaw','2026-12-03','developer_tool','Zhipu_KnowledgeAtlas_daily.csv','MiniMax_daily.csv'),
        ('MiniMax','00100.HK','M4 availability','2026-12-04','foundation_model','MiniMax_daily.csv','Zhipu_KnowledgeAtlas_daily.csv'),
        ('MiniMax','00100.HK','MFlashKV source release','2026-12-07','inference_infrastructure','MiniMax_daily.csv','Zhipu_KnowledgeAtlas_daily.csv'),
        ('Zhipu','02513.HK','ZCode v4.2.0 M4 support','2026-12-08','developer_tool','Zhipu_KnowledgeAtlas_daily.csv','MiniMax_daily.csv'),
        ('MiniMax','00100.HK','M4 Highspeed after close','2026-12-15','api_release','MiniMax_daily.csv','Zhipu_KnowledgeAtlas_daily.csv'),
        ('MiniMax','00100.HK','M4 US hosting after close','2026-12-18','api_distribution','MiniMax_daily.csv','Zhipu_KnowledgeAtlas_daily.csv'),
        ('Wenge AI','01956.HK','Repurchase and issuance mandates approved after close','2026-12-18','capital_allocation','WengeAI_daily.csv','Zhipu_KnowledgeAtlas_daily.csv'),
        ('Zhipu','02513.HK','December share awards after close','2026-12-21','share_award','Zhipu_KnowledgeAtlas_daily.csv','MiniMax_daily.csv'),
        ('MiniMax','00100.HK','M4 EDA partnerships','2026-12-22','enterprise_distribution','MiniMax_daily.csv','Zhipu_KnowledgeAtlas_daily.csv'),
        ('Zhipu','02513.HK','GLM-5.4 weights after close','2026-12-24','model_weights','Zhipu_KnowledgeAtlas_daily.csv','MiniMax_daily.csv'),
    ]]
    supplement = event_panel.event_panel_rows(events)
    supplement.loc[supplement.drift_days.eq(0), ['drift_mean', 'drift_peer']] = None
    supplement.loc[supplement.day0.ge('2026-10-20'), 'source_type'] = 'official dated release; intraday timing unverified; provisional window; overlapping news'
    supplement.loc[supplement.event.eq('Technology export registration after close'), 'source_type'] = 'HKEX 2026-10-23 22:33 Beijing; first subsequent session 2026-10-26; drift completeness reported separately'
    supplement.loc[supplement.event.eq('H-share repurchase intention after close'), 'source_type'] = 'HKEX 2026-11-10 19:05 Beijing; first subsequent session Nov11; intention not executed repurchases'
    supplement.loc[supplement.event.eq('Related-party EGM results after close'), 'source_type'] = 'HKEX 2026-11-13 22:40 Beijing; first subsequent session Nov16; governance vote'
    supplement.loc[supplement.event.eq('GLM-5.4 Coding Plan availability'), 'source_type'] = 'Official Nov23 release; earlier intraday availability reported secondhand; provisional and overlaps ZCode 4.0.0'
    supplement.loc[supplement.event.eq('Proposed H-share buyback after close'), 'source_type'] = 'HKEX Nov26 18:05 Beijing; first subsequent session Nov27; proposal predates Dec17 shareholder approval'
    supplement.loc[supplement.event.eq('Issue mandate and EGM circular after close'), 'source_type'] = 'HKEX Nov30 18:38 Beijing; first subsequent close Dec1; proposed 20% H-share issue mandate'
    supplement.loc[supplement.event.eq('GLM-5.4 in AutoClaw'), 'source_type'] = 'Official Dec3 date only; provisional window overlaps MiniMax M4 and index implementation'
    supplement.loc[supplement.event.eq('M4 availability'), 'source_type'] = 'Official broad launch Dec3 23:15 Beijing; first subsequent close Dec4; overlaps HSCEI implementation'
    supplement.loc[supplement.event.eq('MFlashKV source release'), 'source_type'] = 'Official Dec7 11:35 Beijing; overlaps M4 reaction, Partner Day and HSCEI effective session'
    supplement.loc[supplement.event.eq('M4 Highspeed after close'), 'source_type'] = 'Official Dec14 23:07 Beijing; first subsequent close Dec15'
    supplement.loc[supplement.event.eq('M4 US hosting after close'), 'source_type'] = 'Official Dec17 16:26 Beijing; first subsequent close Dec18'
    supplement.loc[supplement.event.eq('Repurchase and issuance mandates approved after close'), 'source_type'] = 'HKEX Dec17 17:19 Beijing; first subsequent close Dec18; shareholder approval'
    supplement.loc[supplement.event.eq('December share awards after close'), 'source_type'] = 'HKEX Dec18 21:48 Beijing; first subsequent scheduled session Dec21; conditional employee awards'
    supplement.loc[supplement.event.eq('GLM-5.4 public API'), 'source_type'] = 'Official Dec2 date; public by 12:54 Beijing via East Money; provisional window overlaps AutoClaw and M4'
    supplement.loc[supplement.event.eq('M4 EDA partnerships'), 'source_type'] = 'MiniMax Dec22 12:11 Beijing; midday release overlaps hosting and Zhipu awards'
    supplement.loc[supplement.event.eq('GLM-5.4 weights after close'), 'source_type'] = 'Official Dec23 23:49 Beijing post; repository commits also after close; first following half-session Dec24'
    supplement['reaction_full'] = supplement.reaction_days.eq(2)
    supplement.insert(0,'data_cutoff',DATE)
    supplement.to_csv(ROOT/'eventstudy/october_window_update.csv',index=False)
    returns = []
    for company,filename in [('Zhipu','Zhipu_KnowledgeAtlas_daily.csv'),('MiniMax','MiniMax_daily.csv'),('Wenge AI','WengeAI_daily.csv')]:
        prices = pd.read_csv(ROOT/'data'/filename).set_index('trade_date').close
        returns.append(dict(company=company,data_cutoff=DATE,close_0930=float(prices.loc[20260930]),
            latest_close=float(prices.loc[CUTOFF]),return_from_0930_pct=(prices.loc[CUTOFF]/prices.loc[20260930]-1)*100,
            return_from_0831_pct=(prices.loc[CUTOFF]/prices.loc[20260831]-1)*100))
    pd.DataFrame(returns).to_csv(ROOT/'eventstudy/october_returns.csv',index=False)
    multiple = float(comps.loc[comps.company.eq('MiniMax'),'multiple_x'].iloc[0])
    peer_price = multiple*r.REV_LTM_USDM/r.SHARES_M*r.USD_HKD
    growth, revenue = reverse.solve_required_path(r.WACC,0.40)
    payload = dict(audit=r.valuation_audit_rows(),comps=comps.where(pd.notna(comps),None).values.tolist(),
        market_date=DATE,market_price=r.MARKET.price_hkd,market_cap_bn=r.MARKET.equity_value_usdm/1000,
        zhipu_multiple=r.MARKET.revenue_multiple,minimax_multiple=multiple,peer_price=peer_price,
        peer_discount_pct=(1-peer_price/r.MARKET.price_hkd)*100,required_revenue_bn=revenue/1000,
        required_growth_2027_pct=growth*100,required_cagr_pct=((revenue/r.REV_2026_USDM)**(1/9)-1)*100,
        weighted_dcf=sum(s.probability*r.project_scenario(s)['per_share_hkd'] for s in r.SCENARIOS),returns=returns)
    (ROOT/'tmp/refresh_1011_workbook.json').write_text(json.dumps(payload),encoding='utf-8')
    print(json.dumps({k:v for k,v in payload.items() if k not in ('audit','comps')},indent=2))
    print(supplement[['event','reaction_days','drift_days','drift_full']].to_string(index=False))

if __name__ == '__main__':
    main()
