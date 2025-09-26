import streamlit as st
import azure.cognitiveservices.speech as speechsdk
import io
import base64
import os
from typing import Optional

# Page configuration
st.set_page_config(
    page_title="Azure AI Speech App",
    page_icon="🎤",
    layout="centered"
)

def get_audio_html(audio_data: bytes) -> str:
    """Create HTML audio player for the synthesized speech"""
    b64 = base64.b64encode(audio_data).decode()
    return f'''
    <audio controls autoplay>
        <source src="data:audio/wav;base64,{b64}" type="audio/wav">
        Your browser does not support the audio element.
    </audio>
    '''

def synthesize_speech(text: str, subscription_key: str, region: str, 
                     voice_name: str = "en-US-AriaNeural") -> Optional[bytes]:
    """
    Synthesize speech using Azure Cognitive Services Speech SDK
    
    Args:
        text: Text to synthesize
        subscription_key: Azure Speech service subscription key
        region: Azure region
        voice_name: Voice to use for synthesis
    
    Returns:
        Audio data as bytes or None if synthesis failed
    """
    try:
        # Create speech config
        speech_config = speechsdk.SpeechConfig(
            subscription=subscription_key, 
            region=region
        )
        speech_config.speech_synthesis_voice_name = voice_name
        
        # Create synthesizer with in-memory output
        synthesizer = speechsdk.SpeechSynthesizer(
            speech_config=speech_config,
            audio_config=None  # Use default audio output to get audio data
        )
        
        # Perform synthesis
        result = synthesizer.speak_text_async(text).get()
        
        if result.reason == speechsdk.ResultReason.SynthesizingAudioCompleted:
            return result.audio_data
        elif result.reason == speechsdk.ResultReason.Canceled:
            cancellation_details = result.cancellation_details
            st.error(f"Speech synthesis canceled: {cancellation_details.reason}")
            if cancellation_details.error_details:
                st.error(f"Error details: {cancellation_details.error_details}")
            return None
        else:
            st.error("Speech synthesis failed")
            return None
            
    except Exception as e:
        st.error(f"Error during speech synthesis: {str(e)}")
        return None

def main():
    st.title("🎤 Azure AI Speech App")
    st.markdown("Enter text below and convert it to speech using Azure AI Speech services!")
    
    # Sidebar for configuration
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        # Azure credentials input
        subscription_key = st.text_input(
            "Azure Speech Subscription Key",
            type="password",
            help="Enter your Azure Speech service subscription key"
        )
        
        region = st.text_input(
            "Azure Region",
            value="eastus",
            help="Enter your Azure Speech service region (e.g., eastus, westus2)"
        )
        
        # Voice selection
        voice_options = {
            "Aria (Female, US English)": "en-US-AriaNeural",
            "Davis (Male, US English)": "en-US-DavisNeural",
            "Jenny (Female, US English)": "en-US-JennyNeural",
            "Guy (Male, US English)": "en-US-GuyNeural",
            "Emma (Female, UK English)": "en-GB-EmmaNeural",
            "Ryan (Male, UK English)": "en-GB-RyanNeural"
        }
        
        selected_voice = st.selectbox(
            "Select Voice",
            options=list(voice_options.keys()),
            help="Choose the voice for speech synthesis"
        )
        
        voice_name = voice_options[selected_voice]
    
    # Main content area
    col1, col2 = st.columns([3, 1])
    
    with col1:
        text_input = st.text_area(
            "Enter text to convert to speech:",
            height=150,
            placeholder="Type your message here...",
            help="Enter the text you want to convert to speech"
        )
    
    with col2:
        st.markdown("<br>", unsafe_allow_html=True)  # Add some spacing
        speak_button = st.button(
            "🔊 Speak",
            type="primary",
            use_container_width=True,
            disabled=not text_input.strip()
        )
    
    # Process speech synthesis
    if speak_button and text_input.strip():
        if not subscription_key or not region:
            st.error("⚠️ Please provide both Azure Speech Subscription Key and Region in the sidebar.")
            return
        
        with st.spinner("🎵 Generating speech..."):
            audio_data = synthesize_speech(
                text_input.strip(), 
                subscription_key, 
                region, 
                voice_name
            )
        
        if audio_data:
            st.success("✅ Speech generated successfully!")
            
            # Display audio player
            st.markdown("### 🎧 Audio Player")
            audio_html = get_audio_html(audio_data)
            st.markdown(audio_html, unsafe_allow_html=True)
            
            # Provide download option
            st.download_button(
                label="💾 Download Audio",
                data=audio_data,
                file_name="synthesized_speech.wav",
                mime="audio/wav"
            )
    
    # Information section
    with st.expander("ℹ️ How to use this app"):
        st.markdown("""
        1. **Setup**: Enter your Azure Speech service subscription key and region in the sidebar
        2. **Choose Voice**: Select your preferred voice from the dropdown
        3. **Enter Text**: Type or paste the text you want to convert to speech
        4. **Generate Speech**: Click the "Speak" button to synthesize the audio
        5. **Listen**: Use the audio player to listen to the generated speech
        6. **Download**: Optionally download the audio file
        
        **Getting Azure Speech Service Credentials:**
        - Go to [Azure Portal](https://portal.azure.com/)
        - Create a Speech service resource
        - Copy the subscription key and region from the resource page
        """)
    
    # Footer
    st.markdown("---")
    st.markdown(
        "<div style='text-align: center; color: #666;'>"
        "Powered by Azure AI Speech Services 🚀"
        "</div>",
        unsafe_allow_html=True
    )

if __name__ == "__main__":
    main()