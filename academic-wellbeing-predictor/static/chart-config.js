window.renderTrend = function(data){
+  const ctx = document.getElementById('trend-chart').getContext('2d');
+  const history = (data.forecast && data.forecast.length)?[]:[];
+  // for demo we'll create labels
+  const labels = Array.from({length:7},(_,i)=>'D'+(i+1));
+  if(window._trend_chart){ window._trend_chart.destroy(); }
+  window._trend_chart = new Chart(ctx,{
+    type:'line',
+    data:{labels:labels,datasets:[{label:'Forecast',data:data.forecast,borderDash:[5,5],borderColor:'#60a5fa' }]},
+    options:{responsive:true}
+  });
+  document.getElementById('trend-badge').innerText = data.trend_direction || '';
+}
+
*** End Patch