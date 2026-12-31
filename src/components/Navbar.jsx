import React, { useEffect, useState } from 'react';
import ThemeToggle from './ThemeToggle';
import logoLight from '../assets/images/logo-brand-black.png';
import logoDark from '../assets/images/logo-brand-white.png';

const links = [
  { label: 'Nosotros', href: '/nosotros' },
  { label: 'Servicios', href: '/servicios' },
  { label: 'Sectores', href: '/sectores' },
  { label: 'Capacidades', href: '/capacidades-tecnicas' },
  { label: 'Proceso', href: '/proceso-de-trabajo' },
  { label: 'Catálogo', href: '/proyectos' },
];

export default function Navbar() {
  const [isMenuOpen, setIsMenuOpen] = useState(false);

  useEffect(() => {
    if (!isMenuOpen) return;
    const cerrar = () => setIsMenuOpen(false);
    const alPulsar = ({ key }) => key === 'Escape' && cerrar();
    const escritorio = window.matchMedia('(min-width: 1024px)');
    document.documentElement.style.overflow = 'hidden';
    window.addEventListener('keydown', alPulsar);
    escritorio.addEventListener('change', cerrar);
    return () => {
      document.documentElement.style.overflow = '';
      window.removeEventListener('keydown', alPulsar);
      escritorio.removeEventListener('change', cerrar);
    };
  }, [isMenuOpen]);

  return (
    <>
    <header className="fixed top-0 left-0 z-50 w-full border-b backdrop-blur-xl transition-colors duration-300" style={{ borderColor: 'var(--color-nav-border)', background: 'var(--color-nav-bg)' }}>
      <div className="section-shell flex h-20 items-center justify-between">
        <a href="/" className="block">
          <img src={logoLight.src} alt="MG Cortes & Dobleces" className="h-12 w-auto dark:hidden" />
          <img src={logoDark.src} alt="MG Cortes & Dobleces" className="hidden h-12 w-auto dark:block" />
        </a>
        
        <nav className="hidden items-center gap-7 lg:flex">
          {links.map((link) => (
            <a
              key={link.href}
              href={link.href}
              className="text-sm font-medium text-[var(--color-text-main)] transition-colors hover:text-[var(--color-accent-secondary)]"
            >
              {link.label}
            </a>
          ))}
          <ThemeToggle />
          <a href="/cotizar" className="button-primary px-5 py-2.5 text-xs uppercase tracking-[0.2em]">Cotizar</a>
        </nav>
        
        <div className="flex items-center gap-4 lg:hidden">
          <ThemeToggle />
          <button
            onClick={() => setIsMenuOpen(!isMenuOpen)}
            type="button"
            aria-label={isMenuOpen ? 'Cerrar menú' : 'Abrir menú'}
            aria-controls="menu-movil"
            aria-expanded={isMenuOpen}
            className="relative z-50 flex flex-col gap-1.5 p-1"
          >
            <span className={`block h-0.5 w-6 bg-[var(--color-text-main)] transition-all ${isMenuOpen ? 'translate-y-2 rotate-45' : ''}`}></span>
            <span className={`block h-0.5 w-6 bg-[var(--color-text-main)] transition-all ${isMenuOpen ? 'opacity-0' : ''}`}></span>
            <span className={`block h-0.5 w-6 bg-[var(--color-text-main)] transition-all ${isMenuOpen ? '-translate-y-2 -rotate-45' : ''}`}></span>
          </button>
        </div>
      </div>
    </header>

      {/* Fuera del header: su backdrop-filter limitaría este panel fijo a la altura de la barra. */}
      <nav id="menu-movil" aria-label="Menú móvil" className={`fixed inset-0 z-40 overflow-y-auto transition-[opacity,visibility] duration-200 lg:hidden ${isMenuOpen ? 'visible opacity-100' : 'invisible opacity-0'}`} style={{ background: 'var(--color-bg-main)' }}>
        <div className="flex min-h-full flex-col items-center justify-center gap-7 px-6 pt-28 pb-12">
        {links.map((link) => (
          <a
            key={link.href}
            href={link.href}
            onClick={() => setIsMenuOpen(false)}
            className="text-2xl font-semibold text-[var(--color-brand-primary)] dark:text-white"
          >
            {link.label}
          </a>
        ))}
        <a href="/cotizar" onClick={() => setIsMenuOpen(false)} className="button-primary px-8 py-3 text-base">Cotizar</a>
        </div>
      </nav>
    </>
  );
}
