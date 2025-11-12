from __future__ import annotations

import textwrap
from dataclasses import dataclass
from datetime import date
from typing import List

from flask import Flask, render_template, request

app = Flask(__name__)


@dataclass
class AdvisorProfile:
    ideal_client: str
    location: str
    team_size: str
    assets_under_management: str
    website: str
    focus_areas: List[str]
    value_proposition: str

    @classmethod
    def from_form(cls, form: dict) -> "AdvisorProfile":
        focus_raw = form.get("focus_areas", "")
        focus_items = [item.strip() for item in focus_raw.split(",") if item.strip()]
        return cls(
            ideal_client=form.get("ideal_client", ""),
            location=form.get("location", ""),
            team_size=form.get("team_size", ""),
            assets_under_management=form.get("aum", ""),
            website=form.get("website", ""),
            focus_areas=focus_items,
            value_proposition=form.get("value_proposition", ""),
        )


def _format_focus_areas(areas: List[str]) -> str:
    if not areas:
        return "wealth management"

    if len(areas) == 1:
        return areas[0]

    return ", ".join(areas[:-1]) + f" and {areas[-1]}"


def generate_report(profile: AdvisorProfile) -> dict:
    focus = _format_focus_areas(profile.focus_areas)
    today = date.today().strftime("%B %d, %Y")

    executive_summary = textwrap.dedent(
        f"""
        As of {today}, {profile.team_size}-person advisory team located in {profile.location} is
        positioned to serve {profile.ideal_client} with assets under management of
        {profile.assets_under_management}. {profile.value_proposition} forms the backbone of the
        firm's differentiators, while the existing digital presence at {profile.website or 'their current website'}
        can be refocused around the themes uncovered in this report.
        """
    ).strip()

    market_section = textwrap.dedent(
        f"""
        ### Local Market Intelligence
        * **Regional outlook** – Evaluate demographic shifts in {profile.location} over the last
          five years using census data, chamber of commerce reports, and real estate trends to
          determine neighborhoods that match {profile.ideal_client} profiles.
        * **Affinity clusters** – Identify professional associations, alumni clubs, and
          philanthropic organizations where {profile.ideal_client} are active. Prioritize those
          tied to {focus} to align networking with advisory expertise.
        * **Competitive scan** – Map competing RIAs and private banks in {profile.location}; note
          service gaps in planning, family office coordination, or {focus} to differentiate your
          messaging.
        """
    ).strip()

    targeting_section = textwrap.dedent(
        f"""
        ### Targeting and Acquisition Playbook
        1. **Account-based outreach** – Build a list of 100 high-propensity households or business
           owners using wealth intelligence tools. Tailor introductory sequences referencing
           {profile.value_proposition.lower()} and the specific challenges of {profile.ideal_client}.
        2. **Center of influence flywheel** – Formalize referral partnerships with estate attorneys,
           CPAs, and private bankers who engage {profile.ideal_client} in {profile.location}.
        3. **Localized events** – Host quarterly roundtables on {focus.title()} trends featuring
           local experts; follow up with curated playbooks addressing attendee pain points.
        4. **Digital lead funnels** – Launch gated content tied to tax optimization, liquidity events,
           or generational planning to capture inbound prospects who match the {profile.ideal_client}
           persona.
        """
    ).strip()

    messaging_section = textwrap.dedent(
        f"""
        ### Messaging Architecture
        * **Core narrative** – Position the firm as the go-to partner for {profile.ideal_client}
          navigating complex wealth decisions in {profile.location}, anchored by {focus} expertise.
        * **Proof points** – Showcase case studies that illustrate measurable impact (e.g., tax
          savings, multi-generational planning) achieved through {profile.value_proposition.lower()}.
        * **Tone and voice** – Blend analytical confidence with concierge-level accessibility to
          reassure affluent households that the advisory team is both strategic and responsive.
        * **Website refresh** – Update {profile.website or 'your website'} hero messaging to speak
          directly to {profile.ideal_client}, incorporate interactive planning tools, and surface
          calls-to-action for discovery calls and diagnostic reviews.
        """
    ).strip()

    engagement_section = textwrap.dedent(
        f"""
        ### Engagement Cadence
        * Develop 12-month content calendar featuring monthly deep dives on {focus},
          and bi-weekly market commentary localized for {profile.location} investors.
        * Automate nurture journeys segmented by life stage (emerging wealth builders,
          peak career professionals, and legacy-focused families) with personalized touches from
          the advisory team.
        * Deploy quarterly satisfaction check-ins with existing clients to surface testimonials and
          referral opportunities aligned with the ideal client persona.
        """
    ).strip()

    expansion_section = textwrap.dedent(
        f"""
        ### Strategic Growth Opportunities
        * Evaluate satellite office or virtual advisor options within 25 miles of {profile.location}
          where concentration of {profile.ideal_client} is accelerating.
        * Package specialized service bundles (e.g., liquidity planning, family governance) that
          mirror the needs voiced during discovery and align with {profile.value_proposition.lower()}.
        * Invest in a data-driven CRM stack to track referral velocity, event performance, and
          conversion metrics for each acquisition channel.
        """
    ).strip()

    return {
        "executive_summary": executive_summary,
        "sections": [
            market_section,
            targeting_section,
            messaging_section,
            engagement_section,
            expansion_section,
        ],
    }


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        profile = AdvisorProfile.from_form(request.form)
        report = generate_report(profile)
        return render_template(
            "index.html",
            profile=profile,
            report=report,
            current_year=date.today().year,
        )

    return render_template(
        "index.html",
        profile=None,
        report=None,
        current_year=date.today().year,
    )


@app.route("/health")
def health_check():
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(debug=True)
