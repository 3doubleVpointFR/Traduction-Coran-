/** @type {import('next').NextConfig} */
const nextConfig = {
  eslint: {
    // Les erreurs ESLint ne bloquent pas le build production
    // (elles restent visibles en dev avec `npm run lint`)
    ignoreDuringBuilds: true,
  },
  typescript: {
    // Les erreurs TypeScript ne bloquent pas non plus
    // (à activer en strict mode quand le code sera 100% nettoyé)
    ignoreBuildErrors: true,
  },
  experimental: {
    staleTimes: {
      dynamic: 0,
      static: 0,
    },
  },
  async headers() {
    return [
      {
        source: '/:path*',
        headers: [
          { key: 'Cache-Control', value: 'no-store, no-cache, must-revalidate' },
        ],
      },
      // Le carnet de hadiths (public/hadith) n'est pas fait pour les moteurs de recherche.
      {
        source: '/hadith/:path*',
        headers: [{ key: 'X-Robots-Tag', value: 'noindex, nofollow' }],
      },
    ]
  },
  // Le carnet de hadiths : un site statique construit à part et copié dans public/hadith.
  // Chaque page y est un fichier index.html : on le sert à l'adresse sans le nom du fichier.
  // « afterFiles » : seulement après les fichiers réels, donc sans toucher aux pages d'Un Coran Arab.
  async rewrites() {
    return {
      afterFiles: [
        { source: '/hadith', destination: '/hadith/index.html' },
        { source: '/hadith/:path*', destination: '/hadith/:path*/index.html' },
      ],
    }
  },
};

export default nextConfig;
