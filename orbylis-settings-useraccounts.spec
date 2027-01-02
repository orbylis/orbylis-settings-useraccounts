
Name:           orbylis-settings-useraccounts
Version:        27.0
Release:        %autorelease -b 15
Summary:        User account settings page
License:        GPL-3.0-or-later
URL:            https://github.com/orbylis/orbylis-settings-useraccounts
# This spec lives in the source repository; the archive is "git archive" of the released commit
Source0:        %{name}-%{version}.tar.gz

BuildRequires:  meson
BuildRequires:  gcc
BuildRequires:  vala
BuildRequires:  gettext
BuildRequires:  desktop-file-utils
BuildRequires:  libappstream-glib
BuildRequires:  sassc
BuildRequires:  git
BuildRequires:  pkgconfig(accountsservice)
BuildRequires:  pkgconfig(gee-0.8)
BuildRequires:  pkgconfig(gio-2.0)
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(gnome-desktop-4)
BuildRequires:  pkgconfig(gobject-2.0)
BuildRequires:  pkgconfig(granite-9)
BuildRequires:  pkgconfig(gtk4)
BuildRequires:  pkgconfig(libadwaita-1)
BuildRequires:  pkgconfig(polkit-gobject-1)
BuildRequires:  pkgconfig(pwquality)
BuildRequires:  pkgconfig(orbylissettings)
# It draws the page's header bar, with the back and window buttons
Requires:       orbylis-settings-libs%{?_isa} >= 27.0-15
BuildRequires:  dbus-daemon
BuildRequires:  xorg-x11-server-Xvfb

%description
The page of System Settings for people who use the computer and how they sign
in.

It originated at elementary OS
(https://github.com/elementary/settings-useraccounts) and is now maintained by
Orbylis Desktop.

%prep
%autosetup

%build
%meson 
%meson_build

%install
%meson_install
%find_lang org.orbylis.settings.useraccounts

%check
# Left to the repository's CI: the tests that decode images need glycin's sandbox, which a build root cannot start

%files -f org.orbylis.settings.useraccounts.lang
%license COPYING
%{_libdir}/orbylissettings/
%{_libexecdir}/orbylis-set-homed-admin
%{_metainfodir}/org.orbylis.settings.useraccounts.metainfo.xml
%{_datadir}/polkit-1/actions/org.orbylis.settings.useraccounts.policy

%changelog
%autochangelog
