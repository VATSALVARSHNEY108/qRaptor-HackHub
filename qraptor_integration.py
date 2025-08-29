# Vatsal Varshney
import os
import requests
import json
from typing import Dict, List, Any, Optional
import logging

# when qRaptor give the api it works i check it but that api key was disable automatically so i didn't use it permanently so i integrate gemini api as second option
class QRaptorClient:
    """
    qRaptor integration client for HackHub
    Connects Flask app with qRaptor's agent-native AI platform
    """

    def _init_(self, api_key: Optional[str] = None, base_url: Optional[str] = None):
        self.api_key = api_key or os.environ.get("QRAPTOR_API_KEY")
        self.base_url = base_url or os.environ.get("QRAPTOR_BASE_URL", "https://api.qraptor.ai")
        self.session = requests.Session()

        if self.api_key:
            self.session.headers.update({
                'Authorization': f'Bearer {self.api_key}',
                'Content-Type': 'application/json'
            })

    def trigger_agent(self, agent_id: str, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Trigger a qRaptor agent with input data
        """
        try:
            response = self.session.post(
                f"{self.base_url}/agents/{agent_id}/trigger",
                json=input_data
            )
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            logging.error(f"qRaptor agent trigger failed: {e}")
            return {"success": False, "error": str(e)}

    def team_matching_agent(self, participants: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Use qRaptor's team matching agent for intelligent team formation
        """
        agent_input = {
            "action": "analyze_and_match",
            "participants": participants,
            "criteria": {
                "role_diversity": 0.3,
                "skill_complementarity": 0.25,
                "experience_balance": 0.2,
                "interest_alignment": 0.15,
                "team_size_preference": 0.1
            }
        }

        return self.trigger_agent("team-matcher", agent_input)

    def project_ideas_agent(self, team_profile: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate project ideas using qRaptor's RAG agent
        """
        agent_input = {
            "action": "generate_ideas",
            "team_skills": team_profile.get("skills", []),
            "experience_levels": team_profile.get("experience_levels", []),
            "interests": team_profile.get("interests", []),
            "hackathon_theme": team_profile.get("theme", ""),
            "team_size": team_profile.get("size", 4),
            "duration": team_profile.get("duration", "48 hours")
        }

        return self.trigger_agent("project-generator", agent_input)

    def ai_assistant_agent(self, query: str, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Enhanced AI assistant using qRaptor's conversational agent
        """
        agent_input = {
            "action": "provide_guidance",
            "query": query,
            "context": context or {},
            "expertise_areas": [
                "team_formation",
                "technical_implementation",
                "project_planning",
                "presentation_prep",
                "hackathon_strategy"
            ]
        }

        return self.trigger_agent("hackathon-assistant", agent_input)

    def analytics_agent(self, data_type: str, filters: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Generate analytics using qRaptor's data processing agent
        """
        agent_input = {
            "action": "analyze_data",
            "data_type": data_type,
            "filters": filters or {},
            "metrics": [
                "participant_distribution",
                "team_formation_patterns",
                "success_rates",
                "engagement_metrics"
            ]
        }

        return self.trigger_agent("analytics-processor", agent_input)

    def create_webhook(self, event_type: str, callback_url: str) -> Dict[str, Any]:
        """
        Setup webhook for real-time qRaptor events
        """
        try:
            response = self.session.post(
                f"{self.base_url}/webhooks",
                json={
                    "event_type": event_type,
                    "callback_url": callback_url,
                    "active": True
                }
            )
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            logging.error(f"qRaptor webhook creation failed: {e}")
            return {"success": False, "error": str(e)}

    def export_data_to_vault(self, data: Dict[str, Any], vault_name: str) -> Dict[str, Any]:
        """
        Export participant/team data to qRaptor's data vault
        """
        try:
            response = self.session.post(
                f"{self.base_url}/vault/{vault_name}/import",
                json=data
            )
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            logging.error(f"qRaptor data export failed: {e}")
            return {"success": False, "error": str(e)}


class QRaptorEnhancedFeatures:
    """
    Enhanced HackHub features using qRaptor agents
    """

    def _init_(self):
        self.qraptor = QRaptorClient()

    def enhanced_team_matching(self, participants):
        """
        Intelligent team matching using qRaptor's multi-agent system
        """
        # Prepare participant data for qRaptor
        participant_data = []
        for p in participants:
            participant_data.append({
                "id": p.id,
                "name": p.name,
                "role": p.role,
                "experience_level": p.experience_level,
                "skills": p.skills or [],
                "interests": p.interests or [],
                "preferred_team_size": p.preferred_team_size or 4,
                "availability": p.availability
            })

        # Use qRaptor team matching agent
        result = self.qraptor.team_matching_agent(participant_data)

        if result.get("success"):
            return result.get("team_suggestions", [])
        else:
            # Fallback to original algorithm if qRaptor fails
            from team_matcher import TeamMatcher
            matcher = TeamMatcher()
            return matcher.create_balanced_teams(participants)

    def enhanced_project_ideas(self, team_skills, hackathon_theme="", team_size=4):
        """
        Generate project ideas using qRaptor's RAG agent
        """
        team_profile = {
            "skills": team_skills,
            "theme": hackathon_theme,
            "size": team_size,
            "duration": "48 hours"
        }

        result = self.qraptor.project_ideas_agent(team_profile)

        if result.get("success"):
            return result.get("project_ideas", [])
        else:
            # Fallback to original implementation
            return [
                {
                    "title": "Smart Team Collaboration Platform",
                    "description": "AI-powered platform for enhanced team collaboration during hackathons",
                    "category": "Productivity",
                    "tech_stack": team_skills[:4] if team_skills else ["React", "Python", "OpenAI"],
                    "difficulty": "Intermediate"
                }
            ]

    def enhanced_ai_assistance(self, user_query: str, context: Optional[Dict[str, Any]] = None) -> str:
        """
        Provide AI guidance using qRaptor's conversational agent
        """
        result = self.qraptor.ai_assistant_agent(user_query, context)

        if result.get("success"):
            return result.get("response", "I'm here to help with your hackathon questions!")
        else:
            # Fallback to original AI assistant
            from ai_assistant import get_ai_suggestion
            return get_ai_suggestion(user_query)

    def enhanced_analytics(self, metric_type="overview"):
        """
        Generate insights using qRaptor's analytics agent
        """
        result = self.qraptor.analytics_agent(metric_type)

        if result.get("success"):
            return result.get("analytics", {})
        else:
            # Fallback to basic analytics
            return {"total_participants": 0, "total_teams": 0}


# Global qRaptor client instance
qraptor_client = QRaptorClient()
qraptor_features = QRaptorEnhancedFeatures()
