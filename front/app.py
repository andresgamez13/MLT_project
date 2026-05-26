import sys
import os
os.environ["CUDA_VISIBLE_DEVICES"] = "-1"
ROOT_DIR = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        ".."
    )
)

sys.path.append(ROOT_DIR)

import gradio as gr
from PIL import Image
from keras.models import load_model
import numpy as np
from utils.utils_pipeline import preprocessing_seq, creating_visual_rep, ENCODING_SPECIES

species_images_path = {
    "Heliconius erato": "./images/H_erato.jpg",
    "Heliconius melpomene": "./images/H_melpomene.jpg",
    "Heliconius sara": "./images/H_sara.jpg"
}

def generate_prediction(input_data):

    # Load model trained in notebook
    model = load_model('./model/heliconius_classifier.keras')
    
    # Preprocess the input data 
    processed_input = preprocessing_seq(input_data)
    
    if processed_input == -1:
        return "DNA sequence is too short. Please provide a sequence with at least 600 bases."
    
    image = creating_visual_rep(processed_input)

    img = image.reshape(1,32,32,1) # reshape to match the input shape expected by the model
    # Generate prediction
    prediction = model.predict(img)
    idx = np.argmax(prediction)
    species = ENCODING_SPECIES[idx]

    text_out = f"""
        <div style="
            border:2px solid #cccccc;
            border-radius:12px;
            padding:20px;
            text-align:center;
            margin-top:20px;
            margin-left:auto;
            margin-right:auto;
            background-color:#f8f8f8;
            max-width:400px
        ">

            <div style="
                font-size:28px;
                font-weight:bold;
                font-style:italic;
                color:black;
            ">
                {species}
            </div>

        </div>
        """
    return text_out, species_images_path[species]


with gr.Blocks() as demo:

    gr.Markdown(
        """
        <h1 style='text-align: center;
                   font-size: 40px;
                   font-weight: bold;'>
            Clasificador de <i>Heliconius sp.</i>
        </h1>
        """
    )

    with gr.Row(equal_height=True):

        # izquierda
        sequence_input = gr.Textbox(
            label="Secuencia de ADN",
            placeholder="Pega la secuencia aquí...",
            lines=20,
            scale=1
        )

        # derecha
        output_image = gr.Image(
            label="Prediction",
            type="filepath"
        )

    output_text = gr.HTML()

    with gr.Row():

        gr.Column(scale=4)
        predict_btn = gr.Button(
            "Predecir",
            scale=0,
            min_width=180
        )
        gr.Column(scale=4)

    predict_btn.click(
        fn=generate_prediction,
        inputs=sequence_input,
        outputs=[
            output_text,
            output_image
        ]
    )

demo.launch(share=True)