"""Main entry point for Superscalar CPU Lab (Streamlit application)."""

import streamlit as st

from ui.pages.dashboard import render_dashboard
from ui.pages.dependency_analyzer import render_dependency_analyzer
from ui.pages.experiments import render_experiments
from ui.pages.learning_hub import render_learning_hub
from ui.pages.performance import render_performance_analysis
from ui.pages.preferences import render_help_docs, render_settings
from ui.pages.simulation import (
    render_execution_visualizer,
    render_instruction_editor,
    render_processor_config,
)
from ui.pages.workloads import render_workloads
from ui.sidebar import render_sidebar
from ui.state import init_state
from ui.theme import inject_theme

PAGE_ROUTES = {
    "Dashboard": render_dashboard,
    "Simulation: Processor Configuration": render_processor_config,
    "Simulation: Instruction Editor": render_instruction_editor,
    "Simulation: Execution Visualizer": render_execution_visualizer,
    "Dependency Analyzer": render_dependency_analyzer,
    "Workloads": render_workloads,
    "Performance Analysis": render_performance_analysis,
    "Experiments & Compare": render_experiments,
    "Learning Hub": render_learning_hub,
    "Settings": render_settings,
    "Help & Documentation": render_help_docs,
}


def main() -> None:
    st.set_page_config(
        page_title="Superscalar CPU Lab",
        page_icon="⚡",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    inject_theme()
    init_state()
    render_sidebar()

    active_page = st.session_state.get("active_page", "Dashboard")
    renderer = PAGE_ROUTES.get(active_page, render_dashboard)
    renderer()


if __name__ == "__main__":
    main()
