
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from .models import TradingSetup, ContactMessage, Testimonial, TradingJournal


def home(request):
    setups = TradingSetup.objects.all()
    testimonials = Testimonial.objects.all()

    return render(request, 'index.html', {
        'setups': setups,
        'testimonials': testimonials,
    })


def analysis_detail(request, pk):
    setup = get_object_or_404(TradingSetup, pk=pk)
    return render(request, 'analysis_detail.html', {
        'setup': setup
    })


def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        subject = request.POST.get('subject', '').strip()
        message = request.POST.get('message', '').strip()

        if name and email and subject and message:
            ContactMessage.objects.create(
                name=name,
                email=email,
                subject=subject,
                message=message
            )
            return redirect('/?contact=success#contact')

    return redirect('/#contact')


@login_required
def trading_journal(request):
    trades = TradingJournal.objects.all()

    total_trades = trades.count()
    total_wins = trades.filter(result='WIN').count()
    total_losses = trades.filter(result='LOSS').count()
    breakeven = trades.filter(result='BREAKEVEN').count()

    decided_trades = total_wins + total_losses

    if decided_trades > 0:
        win_rate = round((total_wins / decided_trades) * 100, 2)
    else:
        win_rate = 0

    # TOTAL PROFIT
    total_profit = (
        trades.filter(profit_loss__gt=0)
        .aggregate(total=Sum('profit_loss'))['total'] or 0
    )

    # TOTAL LOSS
    total_loss = (
        trades.filter(profit_loss__lt=0)
        .aggregate(total=Sum('profit_loss'))['total'] or 0
    )

    total_loss = abs(total_loss)

    # NET PROFIT
    net_profit = total_profit - total_loss

    return render(request, 'trading_journal.html', {
        'trades': trades,
        'total_trades': total_trades,
        'total_wins': total_wins,
        'total_losses': total_losses,
        'breakeven': breakeven,
        'win_rate': win_rate,
        'total_profit': total_profit,
        'total_loss': total_loss,
        'net_profit': net_profit,
    })
