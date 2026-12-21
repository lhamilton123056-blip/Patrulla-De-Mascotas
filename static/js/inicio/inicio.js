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

let nextButton = document.getElementById('next');
let prevButton = document.getElementById('prev');
let backButton = document.getElementById('back');
let seemoreButton = document.querySelectorAll('.seemore');
let carousel = document.querySelector('.carousel');
let listHTML = document.querySelector('.carousel .list');

nextButton.onclick = function() {
    showSlider('next');
}
prevButton.onclick = function() {
    showSlider('prev');
}
let unAcceptClick;
const showSlider = (type) => {
    nextButton.style.pointerEvents = 'none';
    prevButton.style.pointerEvents = 'none';

    carousel.classList.remove('prev', 'next');
    let items = document.querySelectorAll('.carousel .list .item');
    if(type === 'next') {
        listHTML.appendChild(items[0]);
        carousel.classList.add('next');
    }
    else{
        let positionLast = items.length -1;
        listHTML.prepend(items[positionLast]);
        carousel.classList.add('prev');
    }
    clearTimeout(unAcceptClick);
    unAcceptClick = setTimeout(() => {
        nextButton.style.pointerEvents = 'auto';
        prevButton.style.pointerEvents = 'auto';
    }, 2000);
}

seemoreButton.forEach(button => {
    button.onclick = function(){
        carousel.classList.add('showDetail');
    }
})
backButton.onclick = function() {
    carousel.classList.remove('showDetail');
}

// ---------------------------------------  slider

document.addEventListener("DOMContentLoaded", () =>{
    gsap.registerPlugin(ScrollTrigger);

    const lenis = new Lenis();

    lenis.on("scroll", ScrollTrigger.update);

    gsap.ticker.add((time) => {
        lenis.raf(time * 1000);
    });

    gsap.ticker.lagSmoothing(0);

    const stickySection = document.querySelector(".sticky");
    const slidesContainer = document.querySelector(".slides");
    const slider = document.querySelector(".slider");
    const slides = document.querySelectorAll(".slide");

    const stickyHeight = window.innerHeight * 6;
    const totalMove = slidesContainer.offsetWidth - slider.offsetWidth;
    const slideWidth = slider.offsetWidth;

    slides.forEach((slide) => {
        const title = slide.querySelector(".title h1");
        gsap.set(title, {y: -200}); 
    });

    let currentVisibleIndex = null;

    const observer = new IntersectionObserver(
        (entries ) =>{
                entries.forEach((entry) => {
                    const currentIndex = Array.from(slides).indexOf(entry.target);
                    const titles = Array.from(slides).map((slide) => 
                        slide.querySelector(".title h1")
                );

            if(entry.intersectionRatio >= 0.25) {
                currentVisibleIndex = currentIndex;
                titles.forEach((title, index) => {
                    gsap.to(title, {
                        y: index === currentIndex ? 0 : -200,
                        duration: 0.5,
                        ease: "power2.out",
                        overwrite: true,
                    });
                });
            }else if (
                entry.intersectionRatio < 0.25 && 
                currentVisibleIndex === currentIndex
            ) {
                const prevIndex = currentIndex -1;
                currentVisibleIndex = prevIndex >=0 ? prevIndex : null;

                titles.forEach((title, index) => {
                    gsap.to(title, {
                        y: index === prevIndex ? 0 : -200,
                        duration: 0.5,
                        ease:"power2.out",
                        overwrite: true,
                    });
                });
            }
        });

    
      }, {
            root: slider,
            threshold: [0, 0.25], 
        }
    );

    slides.forEach((slide) => observer.observe(slide));
    ScrollTrigger.create({
        trigger:stickySection,
        start:"top top",
        end: `+=${stickyHeight}px`,
        scrub:1,
        pin:true,
        pinSpacing:true,
        onUpdate:(self) => {
            const progress = self.progress;
            const mainMove = progress * totalMove;

            gsap.set(slidesContainer, {
                x: -mainMove,
            });

            const currentSlide = Math.floor(mainMove / slideWidth);
            const sliderProgress = (mainMove % slideWidth) / slideWidth;


            slides.forEach((slide, index) => {
                const image = slide.querySelector("img");

                if(image){
                    if(index === currentSlide || index === currentSlide + 1){
                            const  relativeProgress = index === currentSlide ? sliderProgress : sliderProgress -1;
                            const parallaxAmout = relativeProgress * slideWidth * 0.25;
                            gsap.set(image, {
                                x: parallaxAmout,
                                scale:1.35,
                            });
                    }else{
                        gsap.set(image, {
                            x:0,
                            scale:1.35,
                        });
                    }
                }
            });
        },
    });
});
