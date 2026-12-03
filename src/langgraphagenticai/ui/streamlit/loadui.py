import streamlit as st

from src.langgraphagenticai.ui.uiconfig import Config


class LoadStreamlitUI:
    def __init__(self):
        self.config = Config()
        self.user_controls = {}

    def load_streamlit_ui(self):
        st.set_page_config(
            page_title="🤖 " + self.config.get_page_title(),
            layout="wide"
        )

        st.header("🤖 " + self.config.get_page_title())

        with st.sidebar:

            # Get options from config
            llm_options = self.config.get_llm_options()
            usecase_options = self.config.get_usecase_options()

            # LLM selection
            self.user_controls["selected_llm"] = st.selectbox(
                "Select LLM", llm_options
            )

            if self.user_controls["selected_llm"] == "OpenAI":

                # Model selection
                model_options = self.config.get_openai_model_options()

                self.user_controls["selected_openai_model"] = st.selectbox(
                    "Select Model", model_options
                )

                self.user_controls["OPENAI_API_KEY"] = st.text_input(
                    "OpenAI API Key",
                    type="password",
                    key="OPENAI_API_KEY"
                )

                # Validate OpenAI API key
                if not self.user_controls["OPENAI_API_KEY"]:
                    st.warning(
                        "⚠️ Please enter your OpenAI API key. "
                        "https://platform.openai.com/api-keys"
                    )

            # Use case selection
            self.user_controls["selected_usecase"] = st.selectbox(
                "Select Usecases", usecase_options
            )

            if self.user_controls["selected_usecase"] == "Chatbot With Web Search":

                self.user_controls["TAVILY_API_KEY"] = st.text_input(
                    "TAVILY API Key",
                    type="password",
                    key="TAVILY_API_KEY"
                )

                # Validate Tavily API key
                if not self.user_controls["TAVILY_API_KEY"]:
                    st.warning(
                        "⚠️ Please enter your TAVILY API key. "
                        "https://app.tavily.com/home"
                    )

        return self.user_controls