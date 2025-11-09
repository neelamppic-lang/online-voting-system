from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from django.db.models import Count
from django.contrib.auth.models import User
from .models import Election, Candidate, Vote, AuditLog
from .forms import RegisterForm


# -------------------------------
# Base View
# -------------------------------
def base_view(request):
    return render(request, 'base.html')


# -------------------------------
# Register View
# -------------------------------
def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Registration successful. Please log in.")
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})


# -------------------------------
# Login View
# -------------------------------
def login_view(request):
    # Agar user already logged in hai to election list pe bhej do
    if request.user.is_authenticated:
        return redirect('election_list')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('election_list')
        else:
            messages.error(request, "Invalid username or password.")
    return render(request, 'login.html')


# -------------------------------
# Logout View
# -------------------------------
def logout_view(request):
    logout(request)
    return redirect('login')


# -------------------------------
# List all elections
# -------------------------------
def election_list(request):
    elections = Election.objects.all().annotate(candidate_count=Count('candidates')).order_by('-start_time')
    return render(request, 'election_list.html', {'elections': elections})


# -------------------------------
# Election details with candidates
# -------------------------------
@login_required
def election_detail(request, pk):
    election = get_object_or_404(Election, pk=pk)

    import logging
    logger = logging.getLogger(__name__)
    logger.info(f"Now: {timezone.now()}, Start: {election.start_time}, End: {election.end_time}, is_open: {election.is_open()}")
     
    candidates = election.candidates.all()
    voted = Vote.objects.filter(election=election, voter=request.user).exists()
    return render(request, 'election_detail.html', {
        'election': election,
        'candidates': candidates,
        'voted': voted
    })


# -------------------------------
# Cast vote
# -------------------------------
@login_required
def cast_vote(request, pk):
    election = get_object_or_404(Election, pk=pk)

    # Check if election is open
    if not election.is_open():
        messages.error(request, "Election is not open for voting.")
        return redirect('election_detail', pk=pk)

    # Prevent multiple votes
    if Vote.objects.filter(election=election, voter=request.user).exists():
        messages.error(request, "You have already voted in this election.")
        return redirect('election_detail', pk=pk)

    if request.method == 'POST':
        candidate_id = request.POST.get('candidate_id')
        if not candidate_id:
            messages.error(request, "No candidate selected.")
            return redirect('election_detail', pk=pk)

        candidate = get_object_or_404(Candidate, pk=candidate_id, election=election)

        # Record vote
        Vote.objects.create(election=election, candidate=candidate, voter=request.user)

        # Log the action
        AuditLog.objects.create(user=request.user, action=f"Voted in {election.title}")

        messages.success(request, "Your vote has been recorded successfully!")

        # Redirect to success page
        return render(request, "vote_success.html", {
            "election": election,
            "candidate": candidate,
        })
 
    # Agar GET request aayi to election detail pe wapas bhej do
    return redirect('election_detail', pk=pk)


# -------------------------------
# Election Results
# -------------------------------
def election_results(request, pk):
    election = get_object_or_404(Election, pk=pk)
    candidates = Candidate.objects.filter(election=election).annotate(
    total_votes=Count('votes')
    ).order_by('-total_votes')

    total_votes = sum(c.total_votes for c in candidates)
    for c in candidates:
        # Ensure float and avoid None
        c.vote_percent = float(c.total_votes / total_votes * 100) if total_votes > 0 else 0.0

    # Winner nikal lo
    winner = candidates.first() if candidates else None

    context = {
        "election": election,
        "candidates": candidates,
        "winner": winner,
    }
    return render(request, "voting/election_result.html", context)




