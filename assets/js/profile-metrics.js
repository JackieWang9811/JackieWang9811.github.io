(function () {
  // A scheduled metrics commit can be newer than the last Pages build.
  var snapshotUrl =
    "https://raw.githubusercontent.com/JackieWang9811/JackieWang9811.github.io/master/_data/profile_metrics.json";
  var projects = new Map();
  var live = new Set();

  function fetchJson(url) {
    return fetch(url, { cache: "no-store" }).then(function (response) {
      if (!response.ok) {
        throw new Error("Unable to fetch metrics");
      }
      return response.json();
    });
  }

  function showStars(repo, count, isLive) {
    if (!Number.isInteger(count) || count < 0 || (!isLive && live.has(repo))) {
      return;
    }
    if (isLive) {
      live.add(repo);
    }
    projects.get(repo).forEach(function (node) {
      node.textContent = count.toLocaleString("en-US");
    });
  }

  document.querySelectorAll("[data-github-stars]").forEach(function (node) {
    var repo = node.getAttribute("data-github-stars");
    if (!projects.has(repo)) {
      projects.set(repo, []);
    }
    projects.get(repo).push(node);
  });

  fetchJson(snapshotUrl)
    .then(function (metrics) {
      document.querySelectorAll("[data-profile-metric]").forEach(function (node) {
        var value = metrics[node.getAttribute("data-profile-metric")];
        if (value) {
          node.textContent = value;
        }
      });
      projects.forEach(function (_, repo) {
        if (metrics.project_stars) {
          showStars(repo, metrics.project_stars[repo], false);
        }
      });
    })
    .catch(function () {
      // Keep the values rendered by Jekyll if the snapshot is unavailable.
    });

  projects.forEach(function (_, repo) {
    fetchJson("https://api.github.com/repos/" + repo)
      .then(function (info) {
        showStars(repo, info.stargazers_count, true);
      })
      .catch(function () {
        // Rate-limited visitors still see the latest available snapshot.
      });
  });
})();
