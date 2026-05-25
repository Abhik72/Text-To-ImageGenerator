import streamlit as st
from model import generate_image

st.set_page_config(page_title="Text to Image Generator", page_icon="🎨", layout="centered")

st.title("🎨 Text to Image Generator")
st.markdown("Generate images from text using **Stable Diffusion**")

prompt = st.text_area(
    "Enter your prompt",
    placeholder="e.g. A futuristic city at sunset with flying cars",
    height=100
)

col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    generate_btn = st.button("✨ Generate Image", use_container_width=True, type="primary")

if generate_btn:
    if not prompt.strip():
        st.warning("⚠️ Please enter a prompt before generating.")
    else:
        with st.spinner("🖼️ Generating your image... this may take a minute..."):
            try:
                image = generate_image(prompt)
                st.image(image, caption=f'"{prompt}"', use_container_width=True)
                st.success("✅ Image generated successfully!")

                # Save and offer download
                image.save("generated_image.png")
                with open("generated_image.png", "rb") as f:
                    st.download_button(
                        label="⬇️ Download Image",
                        data=f,
                        file_name="generated_image.png",
                        mime="image/png"
                    )
            except Exception as e:
                st.error(f"❌ Error generating image: {e}")

st.markdown("---")
st.caption("Powered by Stable Diffusion v1.5 · runwayml/stable-diffusion-v1-5")
