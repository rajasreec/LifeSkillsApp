from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required
from .models import UserProfile, Streak
from django.utils import timezone

def dashboard(request):
    # Get or create profile and streak for the current user
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    streak, _ = Streak.objects.get_or_create(user=request.user)
    
    context = {
        'profile': profile,
        'streak': streak,
    }
    return render(request, 'core/dashboard.html', context)

@require_POST
@login_required
@login_required
def dashboard(request):
    profile, created = UserProfile.objects.get_or_create(user=request.user)

    return render(request, 'core/dashboard.html', {
        'username': request.user.username,
        'streak': profile.streak,
    })
def complete_challenge(request):
    """Handles the AJAX request to update streak and XP."""
    try:
        profile = UserProfile.objects.get(user=request.user)
        streak, _ = Streak.objects.get_or_create(user=request.user)
        
        # Update streak logic
        streak_updated = streak.update_streak()
        
        # Add XP (e.g., 10 XP per challenge)
        xp_gained = 10
        profile.total_xp += xp_gained
        
        # Simple level up logic: Level up every 100 XP
        profile.level = (profile.total_xp // 100) + 1
        
        profile.save()
        
        return JsonResponse({
            'success': True,
            'new_streak': streak.current_streak,
            'new_xp': profile.total_xp,
            'message': 'Challenge completed! Keep up the good work!'
        })
    except Exception as e:
        return JsonResponse({'success': False, 'message': str(e)}, status=400)