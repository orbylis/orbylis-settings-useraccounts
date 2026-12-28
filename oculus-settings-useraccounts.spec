
Name:           oculus-settings-useraccounts
Version:        27.0
Release:        %autorelease -b 15
Summary:        User account settings page
License:        GPL-3.0-or-later
URL:            https://github.com/oculus-desktop/oculus-settings-useraccounts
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
BuildRequires:  pkgconfig(granite-7)
BuildRequires:  pkgconfig(gtk4)
BuildRequires:  pkgconfig(libadwaita-1)
BuildRequires:  pkgconfig(polkit-gobject-1)
BuildRequires:  pkgconfig(pwquality)
BuildRequires:  pkgconfig(switchboard-3)
BuildRequires:  dbus-daemon
BuildRequires:  xorg-x11-server-Xvfb

%description
The page of System Settings for people who use the computer and how they sign
in.

It originated at elementary OS
(https://github.com/elementary/settings-useraccounts) and is now maintained by
Oculus Desktop.

%prep
%autosetup

%build
%meson 
%meson_build

%install
%meson_install
%find_lang com.oculusdesktop.settings.useraccounts

%check
# Left to the repository's CI: the tests that decode images need glycin's sandbox, which a build root cannot start

%files -f com.oculusdesktop.settings.useraccounts.lang
%license COPYING
%{_libdir}/switchboard-3/
%{_libexecdir}/oculus-set-homed-admin
%{_metainfodir}/com.oculusdesktop.settings.useraccounts.metainfo.xml
%{_datadir}/polkit-1/actions/com.oculusdesktop.settings.useraccounts.policy

%changelog
%autochangelog
