import faust

app = faust.App('ecommerce-analytics', broker='kafka://localhost:9092')

class Order(faust.Record):
    order_id: str
    product_id: str
    category: str
    price: float
    quantity: int

class CategoryRevenue(faust.Record):
    category: str
    total_revenue: float

orders_topic = app.topic('orders', value_type=Order)
category_revenue_topic = app.topic('category-revenue', value_type=CategoryRevenue)

category_revenue_table = app.Table('category_revenue', default=float)

@app.agent(orders_topic)
async def process_order(orders):
    async for order in orders:
        revenue = order.price * order.quantity
        category_revenue_table[order.category] += revenue
        
        updated_revenue = CategoryRevenue(
            category=order.category,
            total_revenue=category_revenue_table[order.category]
        )
        await category_revenue_topic.send(value=updated_revenue)
        
        print(f"Processed order {order.order_id} for category {order.category}")

if __name__ == '__main__':
    app.main()