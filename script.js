const generateBtn = document.getElementById("generateBtn");
const promptInput = document.getElementById("prompt");

const workflowCanvas = document.getElementById("workflowCanvas");
const result = document.getElementById("result");



generateBtn.addEventListener("click", async () => {


    const prompt = promptInput.value.trim();



    if (prompt === "") {


        workflowCanvas.innerHTML = `

        <div class="empty-state">

            Please describe a workflow first ✨

        </div>

        `;


        result.innerHTML = `

        <p>

        Waiting for workflow input...

        </p>

        `;


        return;

    }




    // Loading animation


    workflowCanvas.innerHTML = `

    <div class="empty-state">

        ✨ FlowMind AI is creating your workflow...

    </div>

    `;



    result.innerHTML = `

    <div>

        <h3>

        AI Processing

        </h3>


        <p>

        Understanding your request and generating intelligent insights...

        </p>


    </div>

    `;




    try {


        const data = await generateAI(prompt);





        if (data.error) {


            throw new Error(data.error);


        }





        // Render workflow


        if (data.workflow && data.workflow.length > 0) {


            createWorkflow(data.workflow);


        } 
        
        else {


            workflowCanvas.innerHTML = `

            <div class="empty-state">

                No workflow steps generated.

            </div>

            `;


        }






        // Render AI output


        if (data.output) {



            if (typeof marked !== "undefined") {


                result.innerHTML = marked.parse(data.output);


            } 
            
            else {


                result.innerHTML = data.output;


            }



        } 
        
        else {


            result.innerHTML = `

            <p>

            No AI response received.

            </p>

            `;


        }





    } 
    
    
    catch (error) {



        console.error(error);




        workflowCanvas.innerHTML = `

        <div class="empty-state">

            ⚠️ Workflow generation failed.

        </div>

        `;





        result.innerHTML = `

        <div>

            <h3>

            Error

            </h3>


            <p>

            ${error.message}

            </p>


        </div>

        `;



    }



});