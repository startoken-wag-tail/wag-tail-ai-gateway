#!/usr/bin/env python3
"""
Wag-Tail AI Gateway - Open Source Edition
Lightweight AI Gateway for LLM applications
"""

from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import JSONResponse
import uvicorn
import os
import logging
from typing import Dict, Any, Optional
from datetime import datetime

from config_loader import load_config
from plugin_loader import load_plugins
from wag_tail_logger import logger
from utils.llm_utils import call_llm_provider
from utils.auth_utils import validate_api_key
from utils.cache_utils import get_cache, set_cache

# Initialize FastAPI app
app = FastAPI(
    title="Wag-Tail AI Gateway OSS",
    version="4.4.0",
    description="Open Source AI Gateway for LLM Applications"
)

# Global configuration
config = {}
plugins = []

@app.on_event("startup")
async def startup():
    """Initialize gateway on startup"""
    global config, plugins
    
    # Load configuration
    config = load_config()
    logger.info("Configuration loaded")
    
    # Load OSS plugins
    plugins = load_plugins(edition="oss")
    logger.info(f"Loaded {len(plugins)} plugins")
    
    # Create logs directory
    os.makedirs("logs", exist_ok=True)
    
@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "name": "Wag-Tail AI Gateway OSS",
        "version": "4.4.0",
        "status": "running",
        "edition": "open-source"
    }
    
@app.get("/health")
async def health():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "plugins_loaded": len(plugins)
    }
    
@app.post("/chat")
async def chat(request: Request):
    """Main chat endpoint"""
    try:
        # Get request body
        body = await request.json()
        
        # Validate API key
        api_key = request.headers.get("X-API-Key")
        if not validate_api_key(api_key):
            raise HTTPException(status_code=401, detail="Invalid API key")
            
        # Extract prompt
        messages = body.get("messages", [])
        if not messages:
            raise HTTPException(status_code=400, detail="No messages provided")
            
        prompt = messages[-1].get("content", "") if messages else ""
        
        # Check cache
        cached = get_cache(prompt)
        if cached:
            return JSONResponse(content=cached)
            
        # Run through plugin pipeline
        context = {
            "prompt": prompt,
            "api_key": api_key,
            "config": config
        }
        
        for plugin in plugins:
            if hasattr(plugin, "on_request"):
                result = plugin.on_request(request, context)
                if result and result.get("flag") == "blocked":
                    return JSONResponse(
                        content={"error": result.get("reason", "Request blocked")},
                        status_code=403
                    )
                    
        # Call LLM provider
        response = await call_llm_provider(
            prompt=prompt,
            model=body.get("model", config.get("llm", {}).get("model")),
            provider=config.get("llm", {}).get("provider")
        )
        
        # Run through response plugins
        for plugin in plugins:
            if hasattr(plugin, "on_response"):
                plugin.on_response(response, context)
                
        # Cache response
        set_cache(prompt, response)
        
        return JSONResponse(content=response)
        
    except Exception as e:
        logger.error(f"Error processing request: {str(e)}")
        return JSONResponse(
            content={"error": str(e)},
            status_code=500
        )

if __name__ == "__main__":
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=int(os.getenv("PORT", 8000)),
        log_level="info"
    )
