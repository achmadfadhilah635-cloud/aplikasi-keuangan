from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from django.db.models.functions import TruncMonth
from datetime import datetime, timedelta
from .models import Income
from expenses.models import Expense


@login_required
def chart_data(request):
    """
    API endpoint untuk mengirim data income dan expense per bulan
    untuk grafik di dashboard
    """
    # Get current date
    today = datetime.now()
    # Get data for last 12 months
    start_date = today - timedelta(days=365)
    
    # Query income data per month
    income_data = (
        Income.objects
        .filter(user=request.user, date__gte=start_date)
        .annotate(month=TruncMonth('date'))
        .values('month')
        .annotate(total=Sum('amount'))
        .order_by('month')
    )
    
    # Query expense data per month
    expense_data = (
        Expense.objects
        .filter(owner=request.user, date__gte=start_date)
        .annotate(month=TruncMonth('date'))
        .values('month')
        .annotate(total=Sum('amount'))
        .order_by('month')
    )
    
    # Create dictionary for easy lookup
    income_dict = {item['month'].strftime('%Y-%m'): float(item['total']) for item in income_data}
    expense_dict = {item['month'].strftime('%Y-%m'): float(item['total']) for item in expense_data}
    
    # Generate labels and data for last 12 months
    labels = []
    income_values = []
    expense_values = []
    
    month_names_id = ['Jan', 'Feb', 'Mar', 'Apr', 'Mei', 'Jun', 'Jul', 'Agu', 'Sep', 'Okt', 'Nov', 'Des']
    
    for i in range(12):
        month_date = today - timedelta(days=30 * (11 - i))
        month_key = month_date.strftime('%Y-%m')
        month_label = month_names_id[month_date.month - 1]
        
        labels.append(month_label)
        income_values.append(income_dict.get(month_key, 0))
        expense_values.append(expense_dict.get(month_key, 0))
    
    return JsonResponse({
        'labels': labels,
        'income': income_values,
        'expense': expense_values
    })
