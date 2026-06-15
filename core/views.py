from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout
from .models import UserProfile, Streak, Challenge
from .forms import CustomUserCreationForm
from django.contrib.sessions.models import Session
import json

# 🌟 1. DASHBOARD (NO @require_POST HERE!)
@login_required 
def dashboard(request):
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    streak, _ = Streak.objects.get_or_create(user=request.user)
    daily_challenge = Challenge.objects.filter(is_active=True).order_by('?').first()
    
    # Calculate XP progress for the visual bar
    xp_into_current_level = profile.total_xp % 100 
    
    context = {
        'profile': profile,
        'streak': streak,
        'challenge': daily_challenge,
        'xp_percentage': xp_into_current_level,
    }
    return render(request, 'core/dashboard.html', context)

# 🌟 2. OLD COMPLETE BUTTON
@require_POST
@login_required
def complete_challenge(request):
    try:
        data = json.loads(request.body)
        xp_gained = data.get('xp_reward', 10)
        profile = UserProfile.objects.get(user=request.user)
        streak, _ = Streak.objects.get_or_create(user=request.user)
        streak.update_streak()
        profile.total_xp += xp_gained
        profile.level = (profile.total_xp // 100) + 1
        profile.save()
        return JsonResponse({'success': True, 'new_streak': streak.current_streak, 'new_xp': profile.total_xp})
    except Exception as e:
        return JsonResponse({'success': False, 'message': str(e)}, status=400)

# 🌟 3. QUIZ CHECKER
@require_POST
@login_required
def check_answer(request):
    try:
        data = json.loads(request.body)
        challenge_id = data.get('challenge_id')
        selected_answer = data.get('selected_answer')
        challenge = Challenge.objects.get(id=challenge_id)
        
        if selected_answer == challenge.correct_answer:
            profile = UserProfile.objects.get(user=request.user)
            streak, _ = Streak.objects.get_or_create(user=request.user)
            streak.update_streak()
            profile.total_xp += challenge.xp_reward
            profile.level = (profile.total_xp // 100) + 1
            profile.save()
            return JsonResponse({'success': True, 'message': 'Correct! Great job! 🎉', 'new_xp': profile.total_xp, 'new_streak': streak.current_streak})
        else:
            return JsonResponse({'success': False, 'message': 'Not quite right. Try another option!'})
    except Exception as e:
        return JsonResponse({'success': False, 'message': str(e)}, status=400)

# 🌟 4. REGISTRATION
def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = CustomUserCreationForm()
    return render(request, 'core/register.html', {'form': form})

# 🌟 5. LEADERBOARD
def leaderboard(request):
    top_students = UserProfile.objects.select_related('user').order_by('-total_xp')[:10]
    return render(request, 'core/leaderboard.html', {'top_students': top_students})

# 🌟 6. BULLETPROOF LOGOUT (Accepts both GET and POST automatically)
def user_logout(request):
    logout(request)
    return redirect('login')
def clear_all_sessions():
    Session.objects.all().delete()