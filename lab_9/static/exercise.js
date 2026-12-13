// TODO: create an <a> containing an <img>, set href/src to url, and append it.
window.showGeneratedImage = (container, url, prompt) => {
  const hint = document.createElement('p');
  hint.textContent = 'Image reçue : compléter static/exercise.js pour l’afficher.';
  container.append(hint);
};
