from setuptools import setup, find_packages

setup(
    name="wag_tail_llm_routing",
    version="4.3.0",
    packages=find_packages(),
    entry_points={
        "wag_tail_plugins": [
            "wag_tail_llm_routing = wag_tail_llm_routing.llm_routing_plugin:WagTailLLMRoutingPlugin",
        ],
    },
    install_requires=[],
    python_requires=">=3.6",
    author="Startoken",
    description="Dynamic LLM provider routing plugin for Wag-Tail AI Gateway",
)