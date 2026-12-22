from orders.models import Order, RefundRequest
from django.utils import timezone
from .tracking_data import DELIVERY_DATA

def get_order_by_id(order_id):
    try:
        order =Order.objects.get(id=order_id)
        return {
            "order_id": order.id,
            "product_name": order.product_name,
            "amount": str(order.amount),
            "status": order.status,
            "carrier": order.carrier,
            "tracking_number": order.tracking_number,
            "delivery_address": order.delivery_address,
            "ordered_on": order.created_at.strftime("%d %b %Y"), #date month year format
            "days_since_ordered": (timezone.now() - order.created_at).days, #20

        }
         
    
    except Order.DoesNotExist:
        return {"error": f"Order with ID {order_id} does not exist."}

def get_refund_history(user_id):   
    refund_requests = RefundRequest.objects.filter(user_id=user_id).order_by('-created_at')
    history = []
    for refund in refund_requests:
        history.append({
            "order_id": refund.order.id,
            "product_name": refund.order.product_name,
            "amount": str(refund.order.amount),
            "status": refund.status,
            "reason": refund.reason,
            "requested_on": refund.created_at.strftime("%d %b %Y"),
        }) 
        return {
            "total_refund_requests": len(history),
            "history": history
        }

def get_delivery_status(tracking_number,carrier):
    default_response = {
        "status": "Delivered",
        "last_location": "Tracking info unavailable",
        "last_update": "N/A",
        "estimated_delivery": "Contact carrier for details",
        "delay_reason": "No updates from carrier",
    }
    result = DELIVERY_DATA.get(tracking_number, default_response)
    result["tracking_number"] = tracking_number
    result["carrier"] = carrier
    return result
    