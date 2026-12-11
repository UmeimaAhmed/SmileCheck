const form = document.getElementById("assessment-form");
const resultBox = document.getElementById("result");
const statusLine = document.getElementById("form-status");

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  statusLine.textContent = "Sending answers to the Python API…";
  const fd = new FormData(form);
  const payload = {
    age_group: fd.get("age_group"),
    brushing: fd.get("brushing"),
    sugar: fd.get("sugar"),
    dental_visit: fd.get("dental_visit"),
    gum_bleeding: fd.get("gum_bleeding") === "on",
    tooth_pain: fd.get("tooth_pain") === "on"
  };
  try {
    const response = await fetch("/api/assess", {method:"POST", headers:{"Content-Type":"application/json"}, body:JSON.stringify(payload)});
    if (!response.ok) throw new Error("The API could not process these answers.");
    const data = await response.json();
    resultBox.replaceChildren();
    const title = document.createElement("h3"); title.textContent = data.category + " indicator";
    const message = document.createElement("p"); message.textContent = data.message;
    const heading = document.createElement("strong"); heading.textContent = "Suggestions to consider";
    const list = document.createElement("ul");
    data.suggestions.forEach((s) => {const li=document.createElement("li");li.textContent=s;list.appendChild(li);});
    const disclaimer = document.createElement("p"); disclaimer.textContent = data.disclaimer;
    resultBox.append(title,message,heading,list,disclaimer); resultBox.hidden=false;
    statusLine.textContent = "Your result has been generated.";
  } catch (error) {statusLine.textContent = "Connection error: " + error.message;}
});

async function loadDashboard() {
  try {
    const response = await fetch("/api/stats");
    if (!response.ok) throw new Error("Could not load statistics.");
    const data = await response.json();
    const values = [[data.total_records,"Sample records"],[data.reported_caries_percent+"%","Reported caries"],[data.gum_bleeding_percent+"%","Bleeding gums"],[data.recent_dental_visit_percent+"%","Recent dental visit"]];
    const metrics = document.getElementById("metrics"); metrics.replaceChildren();
    values.forEach(([value,label]) => {const card=document.createElement("div");card.className="metric";const s=document.createElement("span");s.textContent=label;const b=document.createElement("strong");b.textContent=value;card.append(s,b);metrics.appendChild(card);});
    drawBarChart("#age-chart",data.caries_by_age,"age_group","caries_percent");
    drawBarChart("#sugar-chart",data.caries_by_sugar,"sugar","caries_percent");
  } catch(error) {document.getElementById("metrics").textContent=error.message;}
}
function drawBarChart(selector, rows, labelKey, valueKey) {
  const host=document.querySelector(selector);host.innerHTML="";
  if(typeof d3==="undefined"){host.textContent="D3 chart library unavailable. Check your internet connection.";return;}
  const width=Math.max(280,host.clientWidth||420),height=235,margin={top:12,right:12,bottom:42,left:38};
  const svg=d3.select(host).append("svg").attr("class","chart-svg").attr("viewBox","0 0 "+width+" "+height);
  const x=d3.scaleBand().domain(rows.map(d=>d[labelKey])).range([margin.left,width-margin.right]).padding(.25);
  const y=d3.scaleLinear().domain([0,100]).range([height-margin.bottom,margin.top]);
  const shortAgeLabels={"6 months to 6 years":"6 mo–6 yr","6 years to 12 years":"6–12 yr","12 to 18 years":"12–18 yr","18-24":"18–24 yr","25-34":"25–34 yr","35-44":"35–44 yr","45-54":"45–54 yr","55+":"55+ yr"};
  const xAxis=svg.append("g").attr("class","axis").attr("transform","translate(0,"+(height-margin.bottom)+")").call(d3.axisBottom(x).tickFormat(d=>labelKey==="age_group"?(shortAgeLabels[d]||d):d));
  if(labelKey==="age_group"){xAxis.selectAll("text").attr("text-anchor","end").attr("transform","rotate(-28)").attr("dx","-0.55em").attr("dy","0.25em");}
  svg.append("g").attr("class","axis").attr("transform","translate("+margin.left+",0)").call(d3.axisLeft(y).ticks(5).tickFormat(d=>d+"%"));
  svg.selectAll(".bar").data(rows).join("rect").attr("class","bar").attr("x",d=>x(d[labelKey])).attr("y",d=>y(+d[valueKey])).attr("width",x.bandwidth()).attr("height",d=>y(0)-y(+d[valueKey])).append("title").text(d=>d[labelKey]+": "+d[valueKey]+"% (n="+d.sample_size+")");
}
loadDashboard();
