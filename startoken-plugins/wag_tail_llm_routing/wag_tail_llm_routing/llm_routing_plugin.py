"""
LLM Routing Plugin for Wag-Tail AI Gateway
Dynamic routing of requests to different LLM providers based on configuration
"""
import logging
from plugins.base import PluginBase

logger = logging.getLogger("wag_tail")

class WagTailLLMRoutingPlugin(PluginBase):
    """
    Dynamic LLM provider routing plugin.
    Routes requests to appropriate LLM providers based on:
    - Organization/group configuration
    - Request headers
    - Prompt content
    - Load balancing rules
    """
    
    name = "wag_tail_llm_routing"
    
    def __init__(self):
        super().__init__()
        logger.info(f"[{self.name}] Initialized LLM Routing Plugin")
        
    def on_request(self, request, context):
        """
        Route LLM requests based on configuration and context.
        The actual routing is handled by the core system's llm_routing_resolver.
        This plugin provides hooks for custom routing logic.
        """
        try:
            # The core system handles the actual routing via llm_routing_resolver
            # This plugin can add custom routing logic if needed
            
            # Example: Check for header override
            headers = request.headers if hasattr(request, 'headers') else {}
            provider_override = headers.get("x-llm-provider", "").lower()
            
            if provider_override:
                context["llm_provider_override"] = provider_override
                logger.info(f"[{self.name}] Provider override requested: {provider_override}")
            
            # The actual routing happens in main.py using llm_routing_resolver
            # This plugin just adds metadata and custom logic
            
            logger.debug(f"[{self.name}] Request processed, routing metadata added")
            
        except Exception as e:
            logger.error(f"[{self.name}] Error in routing plugin: {e}")
            
        return None  # Continue to next plugin
    
    def on_response(self, request, response, context):
        """Add routing metadata to response if needed"""
        try:
            # Add which provider was used to the response headers if available
            if context.get("llm_provider_used"):
                if hasattr(response, 'headers'):
                    response.headers["X-LLM-Provider-Used"] = context["llm_provider_used"]
                    
        except Exception as e:
            logger.error(f"[{self.name}] Error adding response metadata: {e}")
            
        return None  # Continue