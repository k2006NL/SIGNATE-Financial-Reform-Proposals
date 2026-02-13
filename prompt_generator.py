import pandas as pd
import datetime

# 定数：建設業界のベンチマーク（比較基準）
INDUSTRY_AVG = {
    "OP_MARGIN": 3.9,   # 営業利益率平均 (%)
    "CCC": 75.0         # キャッシュ・コンバージョン・サイクル平均 (日)
}

def load_company_data():
    """
    本来はCSVから読み込むが、ここではデモ用に辞書データを返す。
    Simulating data loading from 'data/company_financials.csv'
    """
    return [
        {
            "id": "12044",
            "name": "株式会社12044",
            "location": "茨城",
            "sales": 122,           # 売上高 (億円)
            "op_margin": 3.0,       # 営業利益率 (%)
            "ccc": 150.9,           # CCC (日)
            "op_cf": -16.0,         # 営業CF (億円)
            "tech_asset": "AZUMAテクノロジーセンター / ICT建機",
            "local_context": "圏央道沿いの物流倉庫需要 / 港湾"
        },
        {
            "id": "71768",
            "name": "株式会社71768",
            "location": "高知",
            "sales": 105,
            "op_margin": 6.0,
            "ccc": 153.9,
            "op_cf": -9.2,
            "tech_asset": "Mirai-Remote (遠隔臨場) / 防災技術",
            "local_context": "南海トラフ地震対策 / 高台移転"
        },
        {
            "id": "325042",
            "name": "株式会社325042",
            "location": "新潟",
            "sales": 257,
            "op_margin": 9.0,
            "ccc": 38.5,
            "op_cf": 25.0, # プラス
            "tech_asset": "NK-Smart Site System / 雪国ZEB",
            "local_context": "豪雪対策 / 北信越エリアのインフラ維持"
        }
    ]

def generate_banker_prompt(company):
    """
    企業の財務状況に応じて、銀行審査部長ペルソナのプロンプトを動的に生成する。
    Dynamic Prompt Injection Logic
    """
    
    # 1. 財務ギャップの計算（Preprocessing）
    margin_gap = company['op_margin'] - INDUSTRY_AVG['OP_MARGIN']
    ccc_gap = company['ccc'] - INDUSTRY_AVG['CCC']
    
    # 2. CFの状態判定
    cf_status = "赤字（資金流出）" if company['op_cf'] < 0 else "黒字（資金流入）"
    
    # 3. 戦略の分岐ロジック（Logic Branching）
    # CFが赤字、またはCCCが悪化している場合は「止血・撤退」を強調する
    if company['op_cf'] < 0 or ccc_gap > 30:
        strategy_directive = "【緊急指示】売上拡大路線の即時凍結と、不採算案件からの撤退を提言せよ。"
        tone = "極めて厳格かつ危機感を煽るトーン（外科手術的な改革）"
    else:
        # 財務が健全な場合（新潟など）は「攻め」を指示
        strategy_directive = "【成長指示】潤沢な資金を活かしたM&Aや設備投資による市場シェア拡大を提言せよ。"
        tone = "野心的かつ強気なトーン（圧倒的なエリア制圧）"

    # 4. プロンプトテンプレートへの注入（Injection）
    prompt = f"""
    # Role Definition
    あなたは冷徹な「金融機関の審査部長」です。
    以下の建設企業の財務データに基づき、社長に対してSランク評価に値する事業構造改革提案書を作成してください。

    # Target Company Profile
    - 企業名: {company['name']} ({company['location']})
    - 技術資産: {company['tech_asset']}
    - 地域特性: {company['local_context']}

    # Financial Diagnostics (vs Industry Avg)
    - 営業利益率: {company['op_margin']}% (業界平均比: {margin_gap:+.1f}%)
    - CCC (資金循環): {company['ccc']}日 (業界平均比: {ccc_gap:+.1f}日)
    - 営業CF: {company['op_cf']}億円 -> 現状は「{cf_status}」です。

    # Strategic Directives
    1. {strategy_directive}
    2. 企業の技術資産（{company['tech_asset']}）を、単なるアピールではなく「CCC短縮（現金化）」の手段として定義せよ。
    3. {company['location']}の地域特性（{company['local_context']}）を踏まえた具体的な出口戦略（民間シフト等）を描け。
    4. 文体は「{tone}」で統一すること。

    # Constraint
    - 建設業特有の商慣習（手形サイト、出来高払い、総合評価落札方式）に言及し、玄人感を出すこと。
    """
    
    return prompt

def main():
    # データ読み込み
    companies = load_company_data()
    
    print(f"--- Process Started at {datetime.datetime.now()} ---\n")
    
    for company in companies:
        # プロンプト生成
        prompt = generate_banker_prompt(company)
        
        # 出力（実際はここでAPIを叩く、またはファイルに保存する）
        print(f"Generating prompt for {company['name']}...")
        print("-" * 20)
        print(prompt)
        print("-" * 20 + "\n")
        
    print("--- Process Completed ---")

if __name__ == "__main__":
    main()