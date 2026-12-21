var tl = gsap.timeline({
    scrollTrigger: {
        trigger: ".misyvi",
        start: "0% 80%",  // Ajusta el inicio del trigger para que la animación comience más suavemente
        end: "100% 10%",  // Aumenta el rango de desplazamiento
        scrub: 1.5,       // Agrega un scrub más lento para mayor suavidad
    }
});

tl.to("#imag", {
    top: "135%",
    left: "12%",
    rotate: "30deg",
    ease: "power1.out", 
}, 'imag');

tl.to("#imag", {
    top: "225%",
    left: "5%",
    rotate: "30deg",
    ease: "power1.out",
}, 'otraEtapa');

tl.to("#imag", {
    top: "230%",
    left: "-52%",
    rotate: "0deg",
    ease: "power1.out",
}, 'otraEtapa2');

tl.to("#imag", {
    top: "270%",
    left: "-40%",
    rotate: "-30deg",
    ease: "power3.out",
}, 'otraEtapa3');

tl.to("#imag", {
    top: "310%",
    left: "-40%",
    rotate: "0deg",
    ease: "power1.out",
    
}, 'otraEtapa4');
