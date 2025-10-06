// UI Toggle Logic
const searchForm = document.querySelector('.search-form');
const shoppingCart = document.querySelector('.shopping-cart');
const loginForm = document.querySelector('.login-form');
const navbar = document.querySelector('.navbar');

// Toggle functions
document.querySelector('#search-btn').onclick = (e) => {
    e.preventDefault();
    searchForm.classList.toggle('active');
    shoppingCart.classList.remove('active');
    loginForm.classList.remove('active');
    navbar.classList.remove('active');
};

document.querySelector('#cart-btn').onclick = (e) => {
    e.preventDefault();
    shoppingCart.classList.toggle('active');
    searchForm.classList.remove('active');
    loginForm.classList.remove('active');
    navbar.classList.remove('active');
};

document.querySelector('#login-btn').onclick = (e) => {
    e.preventDefault();
    loginForm.classList.toggle('active');
    shoppingCart.classList.remove('active');
    searchForm.classList.remove('active');
    navbar.classList.remove('active');
};

document.querySelector('#menu-btn').onclick = (e) => {
    e.preventDefault();
    navbar.classList.toggle('active');
    shoppingCart.classList.remove('active');
    searchForm.classList.remove('active');
    loginForm.classList.remove('active');
};

// Close all overlays when clicking outside
document.addEventListener('click', (e) => {
    if (!e.target.closest('.header')) {
        searchForm.classList.remove('active');
        shoppingCart.classList.remove('active');
        loginForm.classList.remove('active');
        navbar.classList.remove('active');
    }
});

// Close on scroll
window.onscroll = () => {
    searchForm.classList.remove('active');
    shoppingCart.classList.remove('active');
    loginForm.classList.remove('active');
    navbar.classList.remove('active');
};

// Sample data for products and reviews
const sampleProducts = [
    { id: 1, name: 'Fresh Orange', price: 5.95, image: './images/product-1.png' },
    { id: 2, name: 'Organic Onion', price: 6.83, image: './images/product-2.png' },
    { id: 3, name: 'Premium Meat', price: 9.52, image: './images/product-3.png' },
    { id: 4, name: 'Fresh Cabbage', price: 3.56, image: './images/product-4.png' },
    { id: 5, name: 'Organic Potato', price: 5.32, image: './images/product-5.png' },
    { id: 6, name: 'Fresh Avocado', price: 7.89, image: './images/product-6.png' },
    { id: 7, name: 'Organic Carrot', price: 3.00, image: './images/product-7.png' },
    { id: 8, name: 'Fresh Lemon', price: 0.50, image: './images/product-8.png' }
];

const sampleReviews = [
    {
        name: "Sainath Reddy",
        image: "./images/sainath.jpg",
        text: "Absolutely love the freshness of the products! Everything was neatly packed and arrived on time. Highly recommend!",
        stars: 5
    },
    {
        name: "Sandeep Kumar",
        image: "./images/sandeep.jpg",
        text: "Great service and fast delivery. The website is easy to use and customer support was very helpful. Will definitely shop again!",
        stars: 4.5
    },
    {
        name: "Sriram Reddy",
        image: "./images/sriram.jpg",
        text: "Impressed with the product quality and seamless payment options. A reliable platform with excellent customer experience.",
        stars: 5
    },
    {
        name: "Vamshi",
        image: "./images/vamshi.jpg",
        text: "Fantastic variety and top-notch customer service. My order arrived earlier than expected and produce was incredibly fresh!",
        stars: 4.5
    },
    {
        name: "Rahul Sharma",
        image: "./images/pic-1.png",
        text: "Great selection of organic vegetables. The delivery was smooth and everything tasted fresh and delicious.",
        stars: 4
    },
    {
        name: "Sneha Raj",
        image: "./images/pic-2.png",
        text: "Quick delivery and premium quality. Loved the packaging and overall shopping experience! Will order again.",
        stars: 5
    }
];

// Initialize Swipers
function initSwipers() {
    // Products Swiper
    if (document.querySelector('#products-grid')) {
        new Swiper('#products-grid', {
            loop: true,
            spaceBetween: 20,
            autoplay: {
                delay: 4000,
                disableOnInteraction: false,
            },
            pagination: {
                el: '#products-grid .swiper-pagination',
                clickable: true,
            },
            breakpoints: {
                0: { slidesPerView: 1 },
                576: { slidesPerView: 2 },
                768: { slidesPerView: 3 },
                1024: { slidesPerView: 4 }
            }
        });
    }

    // Reviews Swiper
    if (document.querySelector('#review-slider')) {
        new Swiper('#review-slider', {
            loop: true,
            spaceBetween: 20,
            autoplay: {
                delay: 5000,
                disableOnInteraction: false,
            },
            pagination: {
                el: '#review-slider .swiper-pagination',
                clickable: true,
            },
            breakpoints: {
                0: { slidesPerView: 1 },
                576: { slidesPerView: 2 },
                992: { slidesPerView: 3 }
            }
        });
    }
}

// Render Products
function renderProducts() {
    const container = document.getElementById('products-grid');
    if (!container) return;

    const wrapper = container.querySelector('.swiper-wrapper');
    wrapper.innerHTML = '';

    sampleProducts.forEach(product => {
        const slide = document.createElement('div');
        slide.className = 'swiper-slide';
        slide.innerHTML = `
            <div class="box">
                <img src="${product.image}" alt="${product.name}" loading="lazy">
                <h1>${product.name}</h1>
                <div class="price">₹${product.price.toFixed(2)}</div>
                <div class="stars">
                    <i class="fas fa-star"></i>
                    <i class="fas fa-star"></i>
                    <i class="fas fa-star"></i>
                    <i class="fas fa-star"></i>
                    <i class="fas fa-star-half-alt"></i>
                </div>
                <button class="btn add-to-cart" data-id="${product.id}">
                    Add to Cart
                </button>
            </div>
        `;
        wrapper.appendChild(slide);
    });

    // Add cart event listeners
    document.querySelectorAll('.add-to-cart').forEach(btn => {
        btn.addEventListener('click', (e) => {
            e.preventDefault();
            const productId = btn.getAttribute('data-id');
            addToCart(productId);
        });
    });
}

// Render Reviews
function renderReviews() {
    const container = document.getElementById('review-slider');
    if (!container) return;

    const wrapper = container.querySelector('.swiper-wrapper');
    wrapper.innerHTML = '';

    sampleReviews.forEach(review => {
        const slide = document.createElement('div');
        slide.className = 'swiper-slide';
        slide.innerHTML = `
            <div class="box">
                <img src="${review.image}" alt="${review.name}" loading="lazy">
                <p>"${review.text}"</p>
                <h3>${review.name}</h3>
                <div class="stars">
                    ${generateStars(review.stars)}
                </div>
            </div>
        `;
        wrapper.appendChild(slide);
    });
}

// Generate star ratings
function generateStars(rating) {
    const fullStars = Math.floor(rating);
    const hasHalfStar = rating % 1 !== 0;
    let starsHTML = '';

    for (let i = 0; i < fullStars; i++) {
        starsHTML += '<i class="fas fa-star"></i>';
    }
    
    if (hasHalfStar) {
        starsHTML += '<i class="fas fa-star-half-alt"></i>';
    }
    
    const emptyStars = 5 - Math.ceil(rating);
    for (let i = 0; i < emptyStars; i++) {
        starsHTML += '<i class="far fa-star"></i>';
    }
    
    return starsHTML;
}

// Cart functionality
let cart = [];

function addToCart(productId) {
    const product = sampleProducts.find(p => p.id == productId);
    if (!product) return;

    const existingItem = cart.find(item => item.id == productId);
    if (existingItem) {
        existingItem.quantity++;
    } else {
        cart.push({
            ...product,
            quantity: 1,
            cartId: Date.now() // Unique ID for cart item
        });
    }

    updateCartDisplay();
    showNotification(`${product.name} added to cart!`);
}

function removeFromCart(cartId) {
    cart = cart.filter(item => item.cartId != cartId);
    updateCartDisplay();
}

function updateCartDisplay() {
    const container = document.getElementById('cart-items-container');
    const totalElement = document.getElementById('cart-total');
    
    if (!container || !totalElement) return;

    container.innerHTML = '';

    if (cart.length === 0) {
        container.innerHTML = '<p style="text-align: center; font-size: 1.4rem; color: var(--light-color);">Your cart is empty</p>';
        totalElement.textContent = 'Total: ₹0.00';
        return;
    }

    let total = 0;
    
    cart.forEach(item => {
        const itemTotal = item.price * item.quantity;
        total += itemTotal;

        const box = document.createElement('div');
        box.className = 'box';
        box.innerHTML = `
            <i class="fas fa-trash remove-item" data-cartid="${item.cartId}"></i>
            <img src="${item.image}" alt="${item.name}" loading="lazy">
            <div class="content">
                <h3>${item.name}</h3>
                <span class="price">₹${item.price.toFixed(2)}</span>
                <span class="quantity">Qty: ${item.quantity}</span>
            </div>
        `;
        container.appendChild(box);
    });

    totalElement.textContent = `Total: ₹${total.toFixed(2)}`;

    // Add event listeners for remove buttons
    document.querySelectorAll('.remove-item').forEach(btn => {
        btn.addEventListener('click', (e) => {
            e.preventDefault();
            const cartId = btn.getAttribute('data-cartid');
            removeFromCart(cartId);
        });
    });
}

// Notification system
function showNotification(message) {
    // Remove existing notification
    const existingNotification = document.querySelector('.notification');
    if (existingNotification) {
        existingNotification.remove();
    }

    const notification = document.createElement('div');
    notification.className = 'notification';
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        background: var(--green);
        color: white;
        padding: 1rem 2rem;
        border-radius: 0.5rem;
        font-size: 1.4rem;
        z-index: 10000;
        transform: translateX(100%);
        transition: transform 0.3s ease;
        box-shadow: var(--box-shadow);
    `;
    notification.textContent = message;

    document.body.appendChild(notification);

    // Animate in
    setTimeout(() => {
        notification.style.transform = 'translateX(0)';
    }, 100);

    // Remove after 3 seconds
    setTimeout(() => {
        notification.style.transform = 'translateX(100%)';
        setTimeout(() => {
            if (notification.parentNode) {
                notification.remove();
            }
        }, 300);
    }, 3000);
}

// Read More functionality
function initReadMoreButtons() {
    // Features read more
    document.querySelectorAll('.feature-read-btn').forEach(btn => {
        btn.addEventListener('click', (e) => {
            e.preventDefault();
            const box = btn.closest('.box');
            const shortText = box.querySelector('.short-text');
            const fullText = box.querySelector('.full-text');
            const isExpanded = fullText.style.display === 'block';

            if (isExpanded) {
                fullText.style.display = 'none';
                shortText.style.display = 'block';
                btn.textContent = 'Read More';
            } else {
                fullText.style.display = 'block';
                shortText.style.display = 'none';
                btn.textContent = 'Read Less';
            }
        });
    });

    // Blogs read more
    document.querySelectorAll('.read-more-btn').forEach(btn => {
        btn.addEventListener('click', (e) => {
            e.preventDefault();
            const content = btn.closest('.content');
            const shortText = content.querySelector('.short-text');
            const fullText = content.querySelector('.full-text');
            const isExpanded = fullText.style.display === 'block';

            if (isExpanded) {
                fullText.style.display = 'none';
                shortText.style.display = 'block';
                btn.textContent = 'Read More';
            } else {
                fullText.style.display = 'block';
                shortText.style.display = 'none';
                btn.textContent = 'Read Less';
            }
        });
    });
}

// Form submissions
function initForms() {
    // Login form
    const loginForm = document.getElementById('login-form');
    if (loginForm) {
        loginForm.addEventListener('submit', (e) => {
            e.preventDefault();
            const email = document.getElementById('login-email').value;
            const password = document.getElementById('login-password').value;
            const message = document.getElementById('login-msg');

            // Simple validation
            if (!email || !password) {
                message.textContent = 'Please fill in all fields';
                message.style.color = 'red';
                return;
            }

            // Simulate login (replace with actual API call)
            message.textContent = 'Login successful!';
            message.style.color = 'green';
            
            setTimeout(() => {
                loginForm.classList.remove('active');
                loginForm.reset();
                message.textContent = '';
            }, 2000);
        });
    }

    // Subscribe form
    const subscribeForm = document.getElementById('subscribe-form');
    if (subscribeForm) {
        subscribeForm.addEventListener('submit', (e) => {
            e.preventDefault();
            const email = subscribeForm.querySelector('input[name="email"]').value;
            
            if (!email) {
                showNotification('Please enter your email');
                return;
            }

            // Simulate subscription (replace with actual API call)
            showNotification('Thank you for subscribing!');
            subscribeForm.reset();
        });
    }

    // Checkout button
    const checkoutBtn = document.getElementById('checkout-btn');
    if (checkoutBtn) {
        checkoutBtn.addEventListener('click', (e) => {
            e.preventDefault();
            
            if (cart.length === 0) {
                showNotification('Your cart is empty!');
                return;
            }

            // Simulate checkout
            const total = cart.reduce((sum, item) => sum + (item.price * item.quantity), 0);
            showNotification(`Order placed! Total: ₹${total.toFixed(2)}`);
            
            // Clear cart
            cart = [];
            updateCartDisplay();
            shoppingCart.classList.remove('active');
        });
    }
}

// Smooth scrolling for navigation links
function initSmoothScrolling() {
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });
}

// Initialize everything when DOM is loaded
document.addEventListener('DOMContentLoaded', function() {
    renderProducts();
    renderReviews();
    initSwipers();
    initReadMoreButtons();
    initForms();
    initSmoothScrolling();
    updateCartDisplay();

    // Add notification styles
    if (!document.querySelector('#notification-styles')) {
        const style = document.createElement('style');
        style.id = 'notification-styles';
        style.textContent = `
            .notification {
                font-family: 'Poppins', sans-serif;
            }
        `;
        document.head.appendChild(style);
    }
});

// Handle window resize
let resizeTimeout;
window.addEventListener('resize', function() {
    clearTimeout(resizeTimeout);
    resizeTimeout = setTimeout(() => {
        // Reinitialize swipers on resize
        initSwipers();
    }, 250);
});