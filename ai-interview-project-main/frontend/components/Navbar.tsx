"use client";

import Link from "next/link";

import { usePathname } from "next/navigation";

const links = [

  {
    name: "Home",
    href: "/",
  },

  {
    name: "Dashboard",
    href: "/dashboard",
  },

  {
    name: "Analyzer",
    href: "/analyzer",
  },

  {
    name: "Contribute",
    href: "/contribute",
  },
];

export default function Navbar() {

  const pathname =
    usePathname();

  return (

    <nav
      className="
        sticky
        top-0
        z-50

        border-b
        border-slate-800

        bg-slate-950/80

        backdrop-blur
      "
    >

      <div
        className="
          max-w-7xl

          mx-auto

          px-6
          py-4

          flex

          items-center
          justify-between
        "
      >

        {/* LOGO */}

        <Link
          href="/"
          className="
            text-2xl

            font-bold

            text-white
          "
        >
          LoopLens AI
        </Link>

        {/* LINKS */}

        <div
          className="
            flex

            items-center

            gap-3
          "
        >

          {links.map(
            (link) => {

              const active =
                pathname ===
                link.href;

              return (

                <Link
                  key={link.href}
                  href={link.href}
                  className={`
                    px-4
                    py-2

                    rounded-xl

                    transition

                    ${
                      active
                        ? "bg-indigo-600 text-white"
                        : "text-slate-400 hover:bg-slate-900 hover:text-white"
                    }
                  `}
                >
                  {link.name}
                </Link>
              );
            }
          )}

        </div>

      </div>

    </nav>
  );
}