// Kyle's mobile is never in the page. It's fetched only when someone taps (src/worker.js, /api/card).
(function () {
  var link = function (f) { return "/api/card?f=" + f + "&k=" + Math.floor(Date.now() / 30000); };
  var save = document.getElementById("save"), mobile = document.getElementById("mobile");
  save.addEventListener("click", function () { save.href = link("vcf"); });
  save.href = "#save";
  mobile.addEventListener("click", function (e) {
    if (mobile.href.indexOf("tel:") === 0) return;
    e.preventDefault();
    fetch(link("tel")).then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (d) {
      mobile.href = "tel:" + d.mobile;
      mobile.removeAttribute("role");
      mobile.querySelector("span").textContent = d.mobile.replace(/^\+61(\d{3})(\d{3})(\d{3})$/, "0$1 $2 $3");
    }).catch(function () { mobile.querySelector("span").textContent = "Please email me instead"; });
  });
})();
