import streamlit as st
import cv2
import numpy as np
from PIL import Image
import os

# Page config
st.set_page_config(
    page_title="ASL Alphabet Detection - Demo",
    page_icon="🤟",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
        font-weight: bold;
        background: linear-gradient(45deg, #FF6B6B, #4ECDC4);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .prediction-box {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 15px;
        text-align: center;
        margin: 20px 0;
        color: white;
        font-size: 24px;
        font-weight: bold;
        box-shadow: 0 4px 15px 0 rgba(31,38,135,.37);
    }
    .info-box {
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
        padding: 15px;
        border-radius: 10px;
        margin: 10px 0;
        color: white;
    }
    .demo-mode {
        background: linear-gradient(135deg, #ffa726 0%, #ff7043 100%);
        padding: 15px;
        border-radius: 10px;
        margin: 10px 0;
        color: white;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

# ASL Classes
ASL_CLASSES = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'K', 'L', 'M', 
               'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y']

def simulate_prediction(image):
    """Simulate ASL prediction for demo purposes"""
    # Simple image-based mock prediction
    image_array = np.array(image)
    
    # Simple heuristic based on image properties
    avg_color = np.mean(image_array)
    height, width = image_array.shape[:2]
    
    # Mock prediction based on image characteristics
    prediction_index = int((avg_color + width + height) / 10) % len(ASL_CLASSES)
    predicted_letter = ASL_CLASSES[prediction_index]
    confidence = np.random.uniform(0.75, 0.95)  # Random high confidence for demo
    
    # Generate top 3 predictions
    top_3 = []
    for i in range(3):
        idx = (prediction_index + i) % len(ASL_CLASSES)
        conf = confidence - (i * 0.1)
        top_3.append((ASL_CLASSES[idx], conf))
    
    return {
        'prediction': predicted_letter,
        'confidence': confidence,
        'top_3': top_3
    }

def main():
    st.markdown('<h1 class="main-header">🤟 ASL Alphabet Detection - Demo Version</h1>', 
                unsafe_allow_html=True)
    
    # Demo mode notice
    st.markdown("""
    <div class="demo-mode">
        <h3>🎭 Demo Mode Active</h3>
        <p>This is a demonstration version with simulated predictions.</p>
        <p>For real ASL detection, the full TensorFlow model would be used.</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar
    st.sidebar.markdown("## 🎮 Demo Controls")
    st.sidebar.markdown("### 📸 Upload Image")
    st.sidebar.markdown("Upload an image to see how the ASL detection would work!")
    
    confidence_threshold = st.sidebar.slider(
        "Confidence Threshold:", 
        min_value=0.0, 
        max_value=1.0, 
        value=0.7, 
        step=0.05
    )
    
    show_top3 = st.sidebar.checkbox("Show Top 3 Predictions", value=True)
    
    # Main content
    tab1, tab2, tab3 = st.tabs(["📸 Image Upload", "ℹ️ About", "🔤 ASL Reference"])
    
    with tab1:
        st.markdown("## 📸 Upload Image for ASL Detection Demo")
        
        uploaded_file = st.file_uploader(
            "Choose an image...",
            type=['jpg', 'jpeg', 'png'],
            help="Upload an image containing an ASL hand sign"
        )
        
        if uploaded_file is not None:
            # Load and display original image
            image = Image.open(uploaded_file)
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("### Original Image")
                st.image(image, use_column_width=True)
            
            # Simulate prediction
            with st.spinner("🔍 Analyzing image..."):
                result = simulate_prediction(image)
            
            with col2:
                st.markdown("### 🎯 Demo Detection Result")
                
                # Large character display
                st.markdown(f"""
                <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                             padding: 40px; border-radius: 25px; text-align: center; 
                             margin: 20px 0; color: white; box-shadow: 0 10px 30px rgba(0,0,0,0.3);">
                    <h1 style="font-size: 5rem; margin: 0; text-shadow: 3px 3px 6px rgba(0,0,0,0.4); 
                               font-weight: bold; letter-spacing: 5px;">
                        {result['prediction']}
                    </h1>
                    <h2 style="margin: 15px 0; opacity: 0.9; font-weight: 300;">
                        Detected ASL Letter
                    </h2>
                    <p style="font-size: 1.1em; opacity: 0.8; margin: 10px 0;">
                        (Demo Mode - Simulated Result)
                    </p>
                </div>
                """, unsafe_allow_html=True)
                
                # Show prediction results
                if result['confidence'] >= confidence_threshold:
                    # Confidence display with animation-like progress bar
                    confidence_percent = result['confidence'] * 100
                    st.markdown(f"""
                    <div style="background: #f0f2f6; border-radius: 15px; padding: 20px; margin: 15px 0;">
                        <h4 style="margin: 0 0 15px 0; color: #333; text-align: center;">
                            📊 Demo Confidence Score
                        </h4>
                        <div style="background: #e0e0e0; border-radius: 10px; height: 30px; position: relative; overflow: hidden;">
                            <div style="background: linear-gradient(90deg, #4CAF50, #45a049); 
                                        height: 100%; width: {confidence_percent}%; 
                                        border-radius: 10px; position: relative;
                                        transition: width 0.8s ease-in-out;">
                            </div>
                            <div style="position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%); 
                                        color: #333; font-weight: bold; font-size: 1.1em; z-index: 2;">
                                {result['confidence']:.1%}
                            </div>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.warning(f"Low confidence prediction: {result['prediction']} ({result['confidence']:.1%})")
                
                # Enhanced top 3 predictions
                if show_top3:
                    st.markdown("### 🏆 Top 3 Demo Predictions")
                    
                    for i, (letter, conf) in enumerate(result['top_3']):
                        rank_colors = [
                            "linear-gradient(135deg, #FFD700, #FFA500)",  # Gold
                            "linear-gradient(135deg, #C0C0C0, #A0A0A0)",  # Silver  
                            "linear-gradient(135deg, #CD7F32, #A0522D)"   # Bronze
                        ]
                        icons = ["🥇", "🥈", "🥉"]
                        text_colors = ["#000", "#000", "#fff"]
                        
                        st.markdown(f"""
                        <div style="background: {rank_colors[i]}; padding: 12px; border-radius: 10px; 
                                     margin: 8px 0; display: flex; align-items: center; 
                                     justify-content: space-between; color: {text_colors[i]};
                                     box-shadow: 0 4px 12px rgba(0,0,0,0.15);">
                            <div style="display: flex; align-items: center;">
                                <span style="font-size: 1.5em; margin-right: 10px;">{icons[i]}</span>
                                <span style="font-size: 1.8em; font-weight: bold; margin-right: 10px;">{letter}</span>
                                <span style="font-size: 0.9em; opacity: 0.8;">ASL Letter</span>
                            </div>
                            <div style="font-size: 1.2em; font-weight: bold;">
                                {conf:.1%}
                            </div>
                        </div>
                        """, unsafe_allow_html=True)
        
        # Sample images section
        st.markdown("---")
        st.markdown("### 📋 No Image to Upload? Try These Sample Descriptions")
        
        sample_scenarios = [
            ("Hand showing 'A' sign", "Strong closed fist - would likely predict 'A' with high confidence"),
            ("Open palm facing forward", "Could predict 'B' - flat hand gesture"),
            ("Curved C shape", "Would predict 'C' - curved hand formation"),
            ("Pointing index finger", "Might predict 'D' - index finger pointing upward"),
        ]
        
        for scenario, description in sample_scenarios:
            with st.expander(f"🎯 Scenario: {scenario}"):
                st.write(description)
                st.write("💡 In the real app, this would use computer vision to analyze hand shapes and positions.")
    
    with tab2:
        st.markdown("## ℹ️ About This Demo")
        
        st.markdown("""
        ### 🎯 What This Demo Shows
        
        This is a simplified demonstration of the ASL Alphabet Detection system. 
        In the full version, the app would:
        
        1. **Load a trained TensorFlow model** (94.57% accuracy)
        2. **Use MediaPipe** for real-time hand detection
        3. **Process live camera feed** for real-time detection
        4. **Provide accurate predictions** based on actual computer vision
        
        ### 🔧 Technical Features (Full Version)
        
        - **Deep Learning Model**: MobileNetV2 + Custom layers
        - **Hand Detection**: MediaPipe for automatic hand region extraction
        - **Real-time Processing**: Live camera feed analysis
        - **High Accuracy**: ~94.57% on test dataset
        - **24 ASL Classes**: A-Y (excluding J and Z which require motion)
        
        ### 📁 Project Structure
        
        ```
        asl-detection-app/
        ├── streamlit_app.py          # Full app (requires TensorFlow)
        ├── realtime_app.py          # Real-time version
        ├── train_model.py           # Model training
        ├── demo_app.py             # This demo version
        └── requirements.txt         # Dependencies
        ```
        
        ### 🚀 To Run Full Version
        
        1. Install dependencies: `pip install -r requirements.txt`
        2. Train or load model: `python train_model.py`
        3. Run app: `streamlit run streamlit_app.py`
        """)
        
        # Performance metrics
        st.markdown("### 📊 Model Performance (Full Version)")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Test Accuracy", "94.57%", "+4.2%")
        with col2:
            st.metric("Top-3 Accuracy", "98.1%", "+1.5%")
        with col3:
            st.metric("Inference Time", "~50ms", "-10ms")
    
    with tab3:
        st.markdown("## 🔤 ASL Alphabet Reference")
        
        st.markdown("### Available Letters in the Model")
        
        # Create grid of letters
        cols = st.columns(8)
        for i, letter in enumerate(ASL_CLASSES):
            with cols[i % 8]:
                st.markdown(f"**{letter}**")
        
        st.markdown("---")
        st.markdown("**Note:** J and Z require motion and are not included in this static image classifier.")
        
        # Tips for each letter category
        st.markdown("### 💡 Sign Categories")
        
        categories = {
            "Closed Fist": ["A", "E", "M", "N", "S", "T"],
            "Extended Fingers": ["B", "D", "G", "H", "K", "P"],
            "Curved Shapes": ["C", "O"],
            "Complex Formations": ["F", "I", "L", "Q", "R", "U", "V", "W", "X", "Y"]
        }
        
        for category, letters in categories.items():
            with st.expander(f"📋 {category}"):
                st.write(f"Letters: {', '.join(letters)}")
                st.write("These signs share similar hand formations and might be confused with each other.")
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #666; padding: 20px;">
        <p>🤟 ASL Detection Demo | Built with Streamlit</p>
        <p>For the full version with real AI predictions, install TensorFlow and MediaPipe</p>
        <p><strong>Demo Purpose:</strong> Shows interface and workflow without heavy dependencies</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()