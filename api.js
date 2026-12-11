const API_URL = "http://127.0.0.1:8000";



async function generateAI(prompt) {


    try {


        const response = await fetch(
            `${API_URL}/generate`,
            {

                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({

                    prompt: prompt

                })

            }
        );



        const data = await response.json();


        return data;



    }


    catch(error){


        console.error(
            "API Error:",
            error
        );


        return {

            error:"Backend not connected"

        };


    }


}








async function analyzeDocument(file){


    try{


        const formData = new FormData();



        formData.append(
            "file",
            file
        );





        const response = await fetch(

            `${API_URL}/upload`,

            {

                method:"POST",

                body:formData

            }

        );





        const data = await response.json();



        return data;



    }


    catch(error){


        console.error(
            "Document Error:",
            error
        );



        return {

            error:"Document upload failed"

        };


    }


}