
from django.contrib import admin
from .models import TradingSetup, ContactMessage, Testimonial, TradingJournal


@admin.register(TradingSetup)
class TradingSetupAdmin(admin.ModelAdmin):
    list_display = ('title', 'symbol', 'timeframe', 'created_at')
    search_fields = ('title', 'symbol')
    list_filter = ('symbol', 'timeframe')


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'created_at')
    search_fields = ('name', 'email', 'subject')
    list_filter = ('created_at',)


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ('name', 'role', 'created_at')
    search_fields = ('name', 'role')


@admin.register(TradingJournal)
class TradingJournalAdmin(admin.ModelAdmin):

    list_display = (
        'symbol',
        'trade_type',
        'entry_price',
        'exit_price',
        'stop_loss',
        'take_profit',
        'result',
        'profit_loss',
        'created_at'
    )

    search_fields = ('symbol', 'notes')

    list_filter = (
        'symbol',
        'trade_type',
        'result',
        'created_at'
    )
