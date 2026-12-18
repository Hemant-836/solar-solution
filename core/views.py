from django.contrib import messages
from django.shortcuts import render, redirect
from .forms import EnquiryForm
from .models import Product, Quotation
from datetime import timedelta
def home(request):
    featured = Product.objects.filter(is_active=True)[:3]
    return render(request, "core/home.html", {"featured": featured})

def about(request):
    return render(request, "core/about.html")

def services(request):
    return render(request, "core/services.html")

def products(request):
    items = Product.objects.filter(is_active=True)
    return render(request, "core/products.html", {"products": items})

def contact(request):
    if request.method == "POST":
        form = EnquiryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Thanks! Your enquiry has been received. Our team will contact you.")
            return redirect("contact")
    else:
        form = EnquiryForm()
    return render(request, "core/contact.html", {"form": form})

def calculator(request):
    estimate = None
    bill = None
    if request.method == "POST":
        try:
            bill = max(0, int(request.POST.get("monthly_bill", "0")))
            # Very rough illustrative assumptions; actual sizing depends on site and tariff.
            monthly_units = bill / 10.0
            capacity = round(monthly_units / 120, 1)
            capacity = max(0.5, capacity) if bill else 0
            low = round(capacity * 45000)
            high = round(capacity * 65000)
            estimate = {"capacity": capacity, "low": low, "high": high}
        except (TypeError, ValueError):
            estimate = None
    return render(request, "core/calculator.html", {"estimate": estimate, "bill": bill})

def track_project(request):
    quotation = None
    error = None
    valid_until = None

    if request.method == "POST":
        arp_number = request.POST.get("arp_number", "").strip().upper()

        if not arp_number:
            error = "Please enter your ARP Number."

        else:
            try:
                quotation = Quotation.objects.get(reference=arp_number)

                valid_until = (
                    quotation.created_at.date()
                    + timedelta(days=quotation.validity_days)
                )

            except Quotation.DoesNotExist:
                error = "Invalid ARP Number. Please check and try again."

    return render(
        request,
        "core/track_project.html",
        {
            "quotation": quotation,
            "error": error,
            "valid_until": valid_until,
        }
    )


def approve_quotation(request, reference):
    if request.method == "POST":
        try:
            quotation = Quotation.objects.get(reference=reference)

            if quotation.approval_status == "PENDING":
                quotation.approval_status = "APPROVED"
                quotation.project_status = "Quotation Approved"
                quotation.save(update_fields=[
                    "approval_status",
                    "project_status"
                ])

                messages.success(request, "Your quotation has been approved successfully.")

            else:
                messages.info(request, "This quotation has already been processed.")

        except Quotation.DoesNotExist:
            messages.error(request, "Invalid ARP Number.")

    return redirect("track_project")