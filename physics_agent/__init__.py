# Import agents from the combined file
from .agent import physics_assistant_agent, root_agent

# Export for ADK discovery
__all__ = ['physics_assistant_agent', 'root_agent']

# Alternative export patterns
agent = root_agent
agents = [root_agent, physics_assistant_agent]