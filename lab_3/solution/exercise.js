window.showGeneratedImage = (container, url, prompt) => {
  const link = document.createElement("a");
  link.href = url;
  link.target = "_blank";
  link.rel = "noopener";
  const image = document.createElement("img");
  image.src = url;
  image.alt = prompt;
  image.className = "chat-image generated-image";
  link.append(image);
  container.append(link);
};
