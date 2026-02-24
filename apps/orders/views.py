from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from apps.accounts.decorators import role_required
from .models import Order
from .forms import OrderForm

@login_required
@role_required(["sales", "manager"])
def order_list(request):
    orders = Order.objects.all()
    return render(request, "orders/list.html", {"orders": orders})

@login_required
@role_required(["sales", "manager"])
def order_create(request):
    form = OrderForm(request.POST or None)
    if form.is_valid():
        order = form.save(commit=False)
        order.created_by = request.user
        order.save()
        return redirect("order_list")
    return render(request, "orders/create.html", {"form": form})

@login_required
@role_required(["sales", "manager"])
def order_edit(request, pk):
    order = get_object_or_404(Order, pk=pk)
    form = OrderForm(request.POST or None, instance=order)
    if form.is_valid():
        form.save()
        return redirect("order_list")
    return render(request, "orders/edit.html", {"form": form})
