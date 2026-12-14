tools = [
    {
        "name": "get_order_info",  # 中文注释  Tool name
        "description": "获取订单信息",  # 中文注释  Description
        "parameters": {
            "type": "object",
            "properties": {
                "order_id": {
                    "type": "string",
                    "description": "The ID of the order to get information for",
                },
            },
            "required": ["order_id"],
            "additionalProperties": False,  # Disallow any properties not specified in the schema
        },
    }
]



def get_order_info(order_id):
    return f"Order {order_id} info"
