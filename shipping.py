def calculate_shipping(amount: int, region: str) -> int:
    """割引後の商品代金（円）と配送地域を受け取り、送料（円）を返す。"""
    if amount >= 5_000:
        return 0

    # ===== ここから編集 =====
    # TODO: 送料無料の対象外の場合は、配送地域に応じた送料を返す。
    # 実装するときは、次の raise NotImplementedError の行を削除する。
    else:
        if region == "通常":
            return 500
        elif region == "遠方":
            return 1000
    # ===== ここまで編集 =====
