from django.shortcuts import render
import razorpay
from django.http import JsonResponse

def index(request):
    return render(request, "myapp/index.html")

def payment(request):
    client = razorpay.Client(auth=("rzp_test_TOqstT2aOcwsAG", "h8Cm0uZbrx8NV7s4X6mXkfKc"))
    data = { "amount": 50000, "currency": "INR", "receipt": "order_rcptid_11" }
    payment = client.order.create(data=data)
    return JsonResponse(payment)
