from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class VoterProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="voterprofile")
    is_verified = models.BooleanField(default=False)
    voter_id = models.CharField(max_length=64, unique=True, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.username

class Election(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    is_active = models.BooleanField(default=False)  
    created_at = models.DateTimeField(auto_now_add=True)

    def is_open(self):
        now = timezone.now()
        return self.is_active and self.start_time <= now <= self.end_time

    def __str__(self):
        return self.title

class Candidate(models.Model):
    election = models.ForeignKey(Election, related_name="candidates", on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    manifesto = models.TextField(blank=True)
    photo = models.ImageField(upload_to="candidates/", null=True, blank=True)
    

    def __str__(self):
        return f"{self.name} ({self.election.title})"

class Vote(models.Model):
    election = models.ForeignKey(Election, on_delete=models.CASCADE)
    candidate = models.ForeignKey(Candidate, on_delete=models.CASCADE, related_name="votes")
    voter = models.ForeignKey(User, on_delete=models.CASCADE)
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("election", "voter")

    def __str__(self):
        return f"{self.voter.username} -> {self.candidate.name}"

class AuditLog(models.Model):
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    action = models.CharField(max_length=200)
    ip_address = models.CharField(max_length=45, blank=True, null=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.timestamp} - {self.action}"

