"""Environnement Managed Agents partagé par run_agent.py et app.py."""

import anthropic

NOM_ENVIRONNEMENT = "linkedin-lead-env"


def obtenir_environnement(client: anthropic.Anthropic) -> str:
    """Réutilise l'environnement linkedin-lead s'il existe, sinon le crée."""
    for environnement in client.beta.environments.list(limit=100):
        if environnement.name == NOM_ENVIRONNEMENT:
            return environnement.id
    return client.beta.environments.create(
        name=NOM_ENVIRONNEMENT,
        config={
            "type": "cloud",
            "networking": {"type": "unrestricted"},
        },
    ).id
