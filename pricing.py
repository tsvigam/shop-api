def calculate_quote(items, products):
    if len(items)==0:
        return 0
    result=0
    product_from_catalog=[]
    for item in items:
        if item["quantity"]<=0:
            raise ValueError("Quantity should be positive")
        temp=(next((product["price"]*item["quantity"] for product in products if product["id"]==item["product_id"]), None))
        if temp is None:
            raise ValueError("Input data incorrect")
        product_from_catalog.append(temp)

    result = sum(product_from_catalog)
    return result