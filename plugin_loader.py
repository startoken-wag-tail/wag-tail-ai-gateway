#!/usr/bin/env python3
"""
Plugin loader for Wag-Tail OSS Edition
Loads only open-source compatible plugins
"""

import importlib
import sys
from pathlib import Path
from typing import List, Any
from wag_tail_logger import logger

def load_plugins(edition: str = "oss") -> List[Any]:
    """Load OSS plugins only"""
    plugins = []
    plugin_dir = Path("startoken-plugins")
    
    # OSS plugins only
    oss_plugins = [
        "wag_tail_basic_guard",
        "wag_tail_key_auth",
        "wag_tail_llm_routing"
    ]
    
    for plugin_name in oss_plugins:
        plugin_path = plugin_dir / plugin_name
        if not plugin_path.exists():
            logger.warning(f"Plugin directory not found: {plugin_name}")
            continue
            
        try:
            # Add plugin path to sys.path
            sys.path.insert(0, str(plugin_path))
            
            # Import plugin module based on actual structure
            if plugin_name == "wag_tail_basic_guard":
                module = importlib.import_module(f"{plugin_name}.basic_guard_plugin")
                plugin_class = getattr(module, "WagTailBasicGuardPlugin")
            elif plugin_name == "wag_tail_key_auth":
                module = importlib.import_module(f"{plugin_name}.key_auth_plugin")
                plugin_class = getattr(module, "WagTailKeyAuthPlugin")
            elif plugin_name == "wag_tail_llm_routing":
                module = importlib.import_module(f"{plugin_name}.llm_routing_plugin")
                plugin_class = getattr(module, "WagTailLLMRoutingPlugin")
            else:
                raise ImportError(f"Unknown plugin: {plugin_name}")
            
            # Instantiate plugin
            plugin_instance = plugin_class()
            plugins.append(plugin_instance)
            
            logger.info(f"Loaded plugin: {plugin_name}")
            
        except Exception as e:
            logger.error(f"Failed to load plugin {plugin_name}: {str(e)}")
            
    return plugins
