from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Trajet
from django.views.generic import ListView
from django.db.models import Count, Sum, Avg, Q
from django.db.models.functions import TruncMonth
from django.db.models import Count, Sum, Avg, Q, F
from django.db.models.functions import TruncMonth
from django.shortcuts import render
from django.db.models import FloatField, ExpressionWrapper, DecimalField
from django.db.models.functions import Cast
from .models import Trajet
from datetime import timedelta, date
import json 

class TrajetListView(ListView):
    model = Trajet
    template_name = "gestion_trajets/list_trajets.html"
    context_object_name = "trajets"
    
@login_required
def trajet_detail(request, trajet_id):
    # Fetch the specific Trajet object or return 404 if not found
    trajet = get_object_or_404(Trajet, pk=trajet_id)
    
    # Calculate additional context if needed
    context = {
        'trajet': trajet,
        'distance': _calculate_distance(trajet.station_depart, trajet.station_arrivee),
        'estimated_arrival': _estimate_arrival_time(trajet),
    }
    
    return render(request, 'gestion_trajets/trajet_detail.html', context)

# Utility functions (optional but recommended)
def _calculate_distance(station_depart, station_arrivee):
    """
    Calculate distance between departure and arrival stations
    Uses Haversine formula or geopy library
    """
    if not station_depart or not station_arrivee:
        return None
    
    try:
        from math import radians, sin, cos, sqrt, atan2
        
        R = 6371  # Earth's radius in kilometers
        
        lat1 = radians(station_depart.latitude)
        lon1 = radians(station_depart.longitude)
        lat2 = radians(station_arrivee.latitude)
        lon2 = radians(station_arrivee.longitude)
        
        dlat = lat2 - lat1
        dlon = lon2 - lon1
        
        a = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlon/2)**2
        c = 2 * atan2(sqrt(a), sqrt(1-a))
        
        return round(R * c, 2)  # Distance in kilometers
    except Exception:
        return None

def _estimate_arrival_time(trajet):
    """
    Estimate arrival time based on duration
    """
    from datetime import timedelta
    
    if trajet.date_trajet and trajet.duree_trajet:
        return trajet.date_trajet + timedelta(minutes=trajet.duree_trajet)
    return None

def trajet_statistics(request):
    # Date range filters (optional)
    start_date = request.GET.get('start_date')
    end_date = request.GET.get('end_date')
    
    # Base queryset with optional date filtering
    trajets = Trajet.objects.all()
    if start_date and end_date:
        trajets = trajets.filter(
            date_trajet__range=[start_date, end_date]
        )
    
    # Overall Statistics
    total_trajets = trajets.count()
    
    # Status Distribution
    status_distribution = trajets.values('statut_trajet').annotate(
        count=Count('id'),
        percentage=ExpressionWrapper(
            Count('id') * 100.0 / total_trajets, 
            output_field=DecimalField(max_digits=5, decimal_places=2)
        )
    ).order_by('-count')
    
    # Monthly Trajectory Analysis
    monthly_trajets = trajets.annotate(
        month=TruncMonth('date_trajet')
    ).values('month', 'statut_trajet').annotate(
        total_trajets=Count('id'),
    ).order_by('month')
    
    # Station Analysis
    top_depart_stations = trajets.values(
        'station_depart__nom_station'
    ).annotate(
        count=Count('id')
    ).order_by('-count')[:5]
    
    top_arrival_stations = trajets.values(
        'station_arrivee__nom_station'
    ).annotate(
        count=Count('id')
    ).order_by('-count')[:5]
    
    # Advanced Metrics
    metrics = {
        'total_trajets': total_trajets,
        'avg_duration': trajets.aggregate(
            avg_duration=Avg('duree_trajet')
        )['avg_duration'],
        'total_prix': trajets.aggregate(
            total_prix=Sum('prix_trajet')
        )['total_prix'],
        'avg_prix': trajets.aggregate(
            avg_prix=Avg('prix_trajet')
        )['avg_prix']
    }
    
    # Recent Trends
    recent_trajets = trajets.order_by('-date_trajet')[:10]
    
    # Time-based Analysis
    recent_week = date.today() - timedelta(days=7)
    time_based_analysis = {
        'trajets_last_week': trajets.filter(date_trajet__gte=recent_week).count(),
        'planified_trajets': trajets.filter(statut_trajet='PLANIFIE').count(),
        'ongoing_trajets': trajets.filter(statut_trajet='EN_COURS').count(),
    }
    status_distribution = list(trajets.values('statut_trajet').annotate(
        count=Count('id'),
        percentage=ExpressionWrapper(
            Count('id') * 100.0 / trajets.count(), 
            output_field=DecimalField(max_digits=5, decimal_places=2)
        )
    ).order_by('-count'))
    
    # Prepare chart-friendly data
    status_chart_data = {
        'labels': [status['statut_trajet'] for status in status_distribution],
        'datasets': [{
            'data': [status['count'] for status in status_distribution],
            'backgroundColor': [
                '#FF6384', '#36A2EB', '#FFCE56', '#4BC0C0',
                '#9966FF', '#FF9F40'
            ]
        }]
    }
    
    # Monthly Trajets Chart Data
    monthly_trajets = list(trajets.annotate(
        month=TruncMonth('date_trajet')
    ).values('month').annotate(
        total_trajets=Count('id')
    ).order_by('month'))
    
    monthly_chart_data = {
        'labels': [trajet['month'].strftime('%B %Y') for trajet in monthly_trajets],
        'datasets': [{
            'label': 'Nombre de Trajets',
            'data': [trajet['total_trajets'] for trajet in monthly_trajets],
            'backgroundColor': 'rgba(75, 192, 192, 0.6)',
            'borderColor': 'rgba(75, 192, 192, 1)',
            'borderWidth': 1
        }]
    }
    
    # Station Analysis Chart Data
    top_stations = list(trajets.values('station_depart__nom_station').annotate(
        count=Count('id')
    ).order_by('-count')[:10])
    
    stations_chart_data = {
        'labels': [station['station_depart__nom_station'] for station in top_stations],
        'datasets': [{
            'label': 'Trajets par Station',
            'data': [station['count'] for station in top_stations],
            'backgroundColor': [
                'rgba(255, 99, 132, 0.6)', 'rgba(54, 162, 235, 0.6)', 
                'rgba(255, 206, 86, 0.6)', 'rgba(75, 192, 192, 0.6)',
                'rgba(153, 102, 255, 0.6)', 'rgba(255, 159, 64, 0.6)'
            ]
        }]
    }
    
    # Prix Analysis
    prix_analysis = list(trajets.values('ligne_trajet').annotate(
        total_prix=Sum('prix_trajet')
    ).order_by('-total_prix')[:10])
    
    prix_chart_data = {
        'labels': [analyse['ligne_trajet'] for analyse in prix_analysis],
        'datasets': [{
            'label': 'Prix Total par Ligne',
            'data': [analyse['total_prix'] for analyse in prix_analysis],
            'backgroundColor': 'rgba(153, 102, 255, 0.6)',
            'borderColor': 'rgba(153, 102, 255, 1)',
            'borderWidth': 1
        }]
    }
    
    # Prepare Context
    context = {
        'status_chart_data': json.dumps(status_chart_data),
        'monthly_chart_data': json.dumps(monthly_chart_data),
        'stations_chart_data': json.dumps(stations_chart_data),
        'prix_chart_data': json.dumps(prix_chart_data),
        'status_distribution': list(status_distribution),
        'monthly_trajets': list(monthly_trajets),
        'top_depart_stations': list(top_depart_stations),
        'top_arrival_stations': list(top_arrival_stations),
        'recent_trajets': recent_trajets,
        'metrics': metrics,
        'time_based_analysis': time_based_analysis,
    }
    
    return render(request, 'gestion_trajets/trajet_statistics.html', context)