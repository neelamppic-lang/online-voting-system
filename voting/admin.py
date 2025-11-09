from django.contrib import admin
from .models import VoterProfile, Election, Candidate, Vote, AuditLog

@admin.register(VoterProfile)
class VoterProfileAdmin(admin.ModelAdmin):
    list_display = ('user','is_verified','voter_id','created_at')

@admin.register(Election)
class ElectionAdmin(admin.ModelAdmin):
    list_display = ('title','start_time','end_time','is_active')

@admin.register(Candidate)
class CandidateAdmin(admin.ModelAdmin):
    list_display = ('name','election')

@admin.register(Vote)
class VoteAdmin(admin.ModelAdmin):
    list_display = ('voter','candidate','election','timestamp')

@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):
    list_display = ('timestamp','user','action','ip_address')
