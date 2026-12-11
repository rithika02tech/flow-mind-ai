const uploadBtn =
document.getElementById("uploadBtn");


const documentInput =
document.getElementById("documentInput");





uploadBtn.addEventListener(
"click",
()=>{


    documentInput.click();


});







documentInput.addEventListener(
"change",
async()=>{


    const file =
    documentInput.files[0];



    if(!file)
        return;





    uploadBtn.innerHTML =
    "Analyzing Document ✨";





    const data =
    await analyzeDocument(file);





    if(data.error){


        alert(data.error);

        return;


    }







    const analysis =
    data.analysis;







    document.querySelector(
        ".document-card"
    ).innerHTML = `



    <div class="upload-icon">

        📄

    </div>




    <h3>

        ${data.filename}

    </h3>




    <p>

        ${analysis.summary}

    </p>




    <div class="document-result">


        <h4>

        Key Points

        </h4>



        <ul>


        ${
            analysis.key_points
            .map(
                point =>
                `<li>${point}</li>`
            )
            .join("")
        }


        </ul>



    </div>



    `;





    if(analysis.workflow){


        createWorkflow(
            analysis.workflow
        );


    }




});