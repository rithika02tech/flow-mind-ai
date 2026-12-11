function createWorkflow(steps) {


    const canvas = document.getElementById("workflowCanvas");


    canvas.innerHTML = "";



    steps.forEach((step, index) => {



        const card = document.createElement("div");


        card.className = "workflow-step";



        let type = "PROCESS";



        if(index === 0){

            type = "TRIGGER";

        }


        else if(index === steps.length - 1){

            type = "OUTPUT";

        }


        else{

            type = "AI AGENT";

        }




        card.innerHTML = `


        <div class="workflow-icon">

            ${index + 1}

        </div>



        <div class="workflow-content">


            <span class="workflow-type">

                ${type}

            </span>


            <h4>

                ${step}

            </h4>



        </div>



        `;



        canvas.appendChild(card);






        // Connection line


        if(index !== steps.length - 1){


            const arrow = document.createElement("div");


            arrow.className = "workflow-arrow";


            arrow.innerHTML = `

            ↓

            `;



            canvas.appendChild(arrow);



        }




    });



}