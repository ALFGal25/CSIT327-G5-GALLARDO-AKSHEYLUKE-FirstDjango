from django.db.models import Count
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, TemplateView

from accounts.models import CustomUser
from campusconnect.mixins import StaffRequiredMixin
from collection.models import Game
from collection.utils import collection_summary


class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = "dashboard/home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        context.update(collection_summary(user))
        context["recent_games"] = Game.objects.filter(owner=user).order_by("-created_at")[:5]
        return context


class UserListView(StaffRequiredMixin, ListView):
    """Admin-only list of every account (never shows passwords)."""

    model = CustomUser
    template_name = "dashboard/user_list.html"
    context_object_name = "member_list"
    paginate_by = 25

    def get_queryset(self):
        return (
            CustomUser.objects
            .annotate(
                game_count=Count("games", distinct=True),
                wanted_count=Count("wanted_games", distinct=True),
            )
            .order_by("-date_joined")
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["total_users"] = CustomUser.objects.count()
        context["total_games"] = Game.objects.count()
        return context