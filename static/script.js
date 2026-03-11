document.getElementById("resumeForm").addEventListener("submit", async function(e){

e.preventDefault();

const data = {
name: document.getElementById("name").value,
email: document.getElementById("email").value,
education: document.getElementById("education").value,
skills: document.getElementById("skills").value,
projects: document.getElementById("projects").value
};

const response = await fetch("/generate_resume",{
method:"POST",
headers:{
"Content-Type":"application/json"
},
body:JSON.stringify(data)
});

if(!response.ok){
alert("Error generating resume");
return;
}

const blob = await response.blob();

const downloadUrl = window.URL.createObjectURL(blob);

const a = document.createElement("a");

a.href = downloadUrl;

a.download = "resume.pdf";

document.body.appendChild(a);

a.click();

a.remove();

window.URL.revokeObjectURL(downloadUrl);

});