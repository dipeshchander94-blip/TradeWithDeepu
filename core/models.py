
from django.db import models


class TradingSetup(models.Model):
    title = models.CharField(max_length=200)
    symbol = models.CharField(max_length=50)
    timeframe = models.CharField(max_length=50)
    analysis = models.TextField()

    image = models.ImageField(
        upload_to='trading_setups/',
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-created_at']


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['-created_at']


class Testimonial(models.Model):
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=100, blank=True)
    review = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['-created_at']


# TRADING JOURNAL MODEL

class TradingJournal(models.Model):

    TRADE_TYPE = [
        ('BUY', 'Buy'),
        ('SELL', 'Sell'),
    ]

    RESULT_CHOICES = [
        ('WIN', 'Win'),
        ('LOSS', 'Loss'),
        ('BREAKEVEN', 'Breakeven'),
    ]

    symbol = models.CharField(max_length=50)

    trade_type = models.CharField(
        max_length=10,
        choices=TRADE_TYPE
    )

    entry_price = models.DecimalField(
        max_digits=15,
        decimal_places=5
    )

    exit_price = models.DecimalField(
        max_digits=15,
        decimal_places=5
    )

    stop_loss = models.DecimalField(
        max_digits=15,
        decimal_places=5
    )

    take_profit = models.DecimalField(
        max_digits=15,
        decimal_places=5
    )

    result = models.CharField(
        max_length=15,
        choices=RESULT_CHOICES
    )

    # PROFIT / LOSS FIELD
    profit_loss = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0
    )

    notes = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.symbol} - {self.result}"

    class Meta:
        ordering = ['-created_at']
