%global ns_dir /opt/cpanel

# OBS builds the 32-bit targets as arch 'i586', and more typical
# 32-bit architecture is 'i386', but 32-bit archive is named 'x86'.
# 64-bit archive is 'x86-64', rather than 'x86_64'.
%if "%{_arch}" == "i586" || "%{_arch}" == "i386"
%global archive_arch x86
%else
%if "%{_arch}" == "x86_64"
%global archive_arch x86-64
%else
%global archive_arch %{_arch}
%endif
%endif

%if 0%{?centos} >= 7 || 0%{?fedora} >= 17 || 0%{?rhel} >= 7
%global with_systemd 1
%else
%global with_systemd 0
%endif

Name:    ea-tomcat101
Vendor:  cPanel, Inc.
Summary: Tomcat
Version: 10.1.63
# Doing release_prefix this way for Release allows for OBS-proof versioning, See EA-4572 for more details
%define release_prefix 1
Release: %{release_prefix}%{?dist}.cpanel
License: Apache License, 2.0
Group:   System Environment/Daemons
URL: http://tomcat.apache.org/

Source0: https://www-us.apache.org/dist/tomcat/tomcat-8/v%{version}/bin/apache-tomcat-%{version}.tar.gz
Source1: ea-podman-local-dir-setup
Source2: README.md
Source3: test.jsp
Source4: pkg.prerm

# if I do not have autoreq=0, rpm build will recognize that the ea_
# scripts need perl and some Cpanel pm's to be on the disk.
# unfortunately they cannot be satisfied via the requires: tags.
Autoreq: 0

Requires: ea-apache24-mod_proxy_ajp
Requires: ea-podman

%description
Tomcat is the servlet container that is used in the official Reference
Implementation for the Java Servlet and JavaServer Pages technologies.
The Java Servlet and JavaServer Pages specifications are developed by
Sun under the Java Community Process.

Tomcat is developed in an open and participatory environment and
released under the Apache Software License version 2.0. Tomcat is intended
to be a collaboration of the best-of-breed developers from around the world.

%prep
%setup -qn apache-tomcat-%{version}

%build
# empty build section

%install
[ "$RPM_BUILD_ROOT" != "/" ] && rm -rf %{buildroot}
mkdir -p $RPM_BUILD_ROOT/opt/cpanel/ea-tomcat101
cp %{SOURCE1} $RPM_BUILD_ROOT/opt/cpanel/ea-tomcat101/ea-podman-local-dir-setup
cp %{SOURCE2} $RPM_BUILD_ROOT/opt/cpanel/ea-tomcat101/README.md
cp %{SOURCE3} $RPM_BUILD_ROOT/opt/cpanel/ea-tomcat101/test.jsp
echo -n "%{version}-%{release_prefix}" > $RPM_BUILD_ROOT/opt/cpanel/ea-tomcat101/pkg-version

mkdir -p $RPM_BUILD_ROOT/opt/cpanel/ea-tomcat101/user-conf
cp -r ./conf/* $RPM_BUILD_ROOT/opt/cpanel/ea-tomcat101/user-conf

cp %{SOURCE1} $RPM_BUILD_ROOT/opt/cpanel/ea-tomcat101/ea-podman-local-dir-setup
cp %{SOURCE2} $RPM_BUILD_ROOT/opt/cpanel/ea-tomcat101/README.md
cp %{SOURCE3} $RPM_BUILD_ROOT/opt/cpanel/ea-tomcat101/test.jsp

mkdir -p $RPM_BUILD_ROOT/opt/cpanel/ea-tomcat101/bin

cat << EOF > $RPM_BUILD_ROOT/opt/cpanel/ea-tomcat101/ea-podman.json
{
    "ports" : [8080, 8009],
    "image" : "docker.io/library/tomcat:%{version}",
    "startup" : {
        "-e" : ["CATALINA_OPTS=-Xmx100m", "CATALINA_BASE=/usr/local/tomcat"],
        "-v" : [
            "conf:/usr/local/tomcat/conf",
            "logs:/usr/local/tomcat/logs",
            "webapps:/usr/local/tomcat/webapps"
        ]
    }
}
EOF

%preun

%include %{SOURCE4}

%clean
[ "$RPM_BUILD_ROOT" != "/" ] && rm -rf %{buildroot}

%files
%defattr(-,root,root,-)
/opt/cpanel/ea-tomcat101
%attr(0655,root,root) /opt/cpanel/ea-tomcat101
%attr(0755,root,root) /opt/cpanel/ea-tomcat101/ea-podman-local-dir-setup
%attr(0644,root,root) /opt/cpanel/ea-tomcat101/ea-podman.json
%attr(0644,root,root) /opt/cpanel/ea-tomcat101/README.md
%attr(0644,root,root) /opt/cpanel/ea-tomcat101/test.jsp
%attr(0644,root,root) /opt/cpanel/ea-tomcat101/pkg-version

%changelog
* Sat Dec 12 2026 EA4 Update Bot <cory.mcintire@webpros.com> - 10.1.63-1
- EA-13702: Update ea-tomcat101 from v10.1.62 to v10.1.63

* Tue Nov 17 2026 Cory McIntire <cory.mcintire@webpros.com> - 10.1.62-1
- EA-13658: Update ea-tomcat101 from v10.1.61 to v10.1.62

* Tue Oct 13 2026 EA4 Update Bot <cory.mcintire@webpros.com> - 10.1.61-1
- EA-13592: Update ea-tomcat101 from v10.1.60 to v10.1.61
- (CVE-2026-101356) Important: HTTP/2 request/response mix-up after error during async processing
- (CVE-2026-101296) Important: JNDIRealm bind credential validation fails open for non-GSSAPI SASL mechanisms
- (CVE-2026-93446) Low: Possible TLS 1.3 connection failures
- (CVE-2026-88041) Low: HTTP/2 trailer header cross-contamination
- (CVE-2026-74049) Low: Jasper JSTL c:redirect omits page abort (SKIP_PAGE)
- (CVE-2026-74048) Low: OpenSSL-FFM FIPS failure does not prevent start-up

* Wed Sep 16 2026 EA4 Update Bot <cory.mcintire@webpros.com> - 10.1.60-1
- EA-13558: Update ea-tomcat101 from v10.1.59 to v10.1.60

* Sat Aug 22 2026 EA4 Update Bot <cory.mcintire@webpros.com> - 10.1.59-1
- EA-13537: Update ea-tomcat101 from v10.1.57 to v10.1.59
- (CVE-2026-66299) Low: DoS in WebSocket chat example

* Thu Jul 09 2026 EA4 Update Bot <cory.mcintire@webpros.com> - 10.1.57-1
- EA-13495: Update ea-tomcat101 from v10.1.56 to v10.1.57

* Thu Jun 25 2026 EA4 Update Bot <cory.mcintire@webpros.com> - 10.1.56-1
- EA-13475: Update ea-tomcat101 from v10.1.55 to v10.1.56
- (CVE-2026-55956) Moderate: Security constraints for default servlet ignored method
- (CVE-2026-55955) Low: EncryptInterceptor not protected against replay attacks
- (CVE-2026-55276) Low: Logged effective web.xml is incomplete
- (CVE-2026-53434) Low: Invalid CRL configuration doesn't trigger failure for FFM Connector
- (CVE-2026-53404) Low: Bad ornext processing in RewriteValve
- (CVE-2026-50229) Low: XSS in number guess example

* Wed May 13 2026 EA4 Update Bot <cory.mcintire@webpros.com> - 10.1.55-1
- EA-13434: Update ea-tomcat101 from v10.1.54 to v10.1.55
- (CVE-2026-43515) Moderate: Security constraints not correctly applied
- (CVE-2026-43512) Moderate: Digest authenticator will authenticate any unknown user
- (CVE-2026-43514) Low: AJP secret compared in non-constant time
- (CVE-2026-43513) Low: LockOutRealm treats user names as case-sensitive
- (CVE-2026-42498) Low: WebSocket authentication header exposure
- (CVE-2026-41293) Low: HTTP/2 request headers not validated
- (CVE-2026-41284) Low: Unbounded read in WebDAV LOCK and PROPFIND handling

* Sat Apr 04 2026 EA4 Update Bot <cory.mcintire@webpros.com> - 10.1.54-1
- EA-13399: Update ea-tomcat101 from v10.1.53 to v10.1.54
- (CVE-2026-34486) Important: The fix for CVE-2026-29146 allowed the bypass of the EncryptInterceptor
- (CVE-2026-34500) Moderate: OCSP checks sometimes soft-fail with FFM even when soft-fail is disabled
- (CVE-2026-34487) Low: Cloud membership for clustering component exposed the Kubernetes bearer token
- (CVE-2026-34483) Low: Incomplete escaping of JSON access logs

* Tue Mar 24 2026 Cory McIntire <cory.mcintire@webpros.com> - 10.1.53-1
- EA-13379: Update ea-tomcat101 from v10.1.52 to v10.1.53

* Tue Feb 24 2026 Cory McIntire <cory.mcintire@webpros.com> - 10.1.52-2
- EA4-248: Update changelog with CVE data.

* Wed Jan 28 2026 Cory McIntire <cory.mcintire@webpros.com> - 10.1.52-1
- EA-13328: Update ea-tomcat101 from v10.1.50 to v10.1.52
- Moderate: Incomplete OCSP verification checks CVE-2026-24734

* Tue Dec 09 2025 Cory McIntire <cory.mcintire@webpros.com> - 10.1.50-1
- EA-13285: Update ea-tomcat101 from v10.1.49 to v10.1.50
- Low: Security constraint bypass CVE-2026-24733
- Moderate: Client certificate verification bypass due to virtual host mapping CVE-2025-66614

* Wed Nov 12 2025 Cory McIntire <cory.mcintire@webpros.com> - 10.1.49-1
- EA-13257: Update ea-tomcat101 from v10.1.48 to v10.1.49

* Tue Oct 21 2025 Cory McIntire <cory.mcintire@webpros.com> - 10.1.48-1
- EA-13223: Update ea-tomcat101 from v10.1.47 to v10.1.48

* Thu Oct 09 2025 Cory McIntire <cory.mcintire@webpros.com> - 10.1.47-1
- EA-13187: Update ea-tomcat101 from v10.1.46 to v10.1.47
- Low: Delayed cleaning of multipart upload temporary files may lead to DoS CVE-2025-61795

* Mon Oct 06 2025 Cory McIntire <cory.mcintire@webpros.com> - 10.1.46-1
- EA-13164: Update ea-tomcat101 from v10.1.45 to v10.1.46

* Mon Sep 08 2025 Cory McIntire <cory.mcintire@webpros.com> - 10.1.45-1
- EA-13090: Update ea-tomcat101 from v10.1.44 to v10.1.45
- Low: Console manipulation via escape sequences in log messages CVE-2025-55754
- Important: Directory traversal via Rewrite Valve with possible remote code execution if PUT is enabled CVE-2025-55752

* Thu Aug 07 2025 Cory McIntire <cory.mcintire@webpros.com> - 10.1.44-1
- EA-13066: Update ea-tomcat101 from v10.1.43 to v10.1.44
- Important: DoS in HTTP/2 due to client triggered stream reset CVE-2025-48989

* Tue Jul 08 2025 Cory McIntire <cory.mcintire@webpros.com> - 10.1.43-1
- EA-13004: Update ea-tomcat101 from v10.1.42 to v10.1.43
- Low: DoS due to overflow in file upload limit CVE-2025-52520
- Important: DoS via excessive HTTP/2 streams CVE-2025-53506

* Tue Jun 10 2025 Cory McIntire <cory.mcintire@webpros.com> - 10.1.42-1
- EA-12927: Update ea-tomcat101 from v10.1.41 to v10.1.42
- [CVE-2025-48976] Allocation of resources for multipart headers with insufficient limits enabled a DoS vulnerability in Apache Commons FileUpload
- [CVE-2025-48988] Allocation of Resources Without Limits or Throttling vulnerability in Apache Tomcat
- [CVE-2025-49125] Authentication Bypass Using an Alternate Path or Channel vulnerability in Apache Tomcat
- [CVE-2025-49124] Untrusted Search Path vulnerability in Apache Tomcat installer for Windows. During installation, the Tomcat installer for Windows used icacls.exe without specifying a full path.

* Tue May 13 2025 Cory McIntire <cory.mcintire@webpros.com> - 10.1.41-1
- EA-12865: Update ea-tomcat101 from v10.1.40 to v10.1.41

* Wed Apr 09 2025 Cory McIntire <cory.mcintire@webpros.com> - 10.1.40-1
- EA-12806: Update ea-tomcat101 from v10.1.39 to v10.1.40
- Important: Denial of Service via invalid HTTP priority header CVE-2025-31650
- Low: Rewrite rule bypass CVE-2025-31651

* Mon Mar 10 2025 Cory McIntire <cory.mcintire@webpros.com> - 10.1.39-1
- EA-12756: Update ea-tomcat101 from v10.1.36 to v10.1.39
- Improve the checks for exposure to and protection against CVE-2024-56337 so that reflection is not used unless required.
- Remote Code Execution and/or Information disclosure and/or malicious content added to uploaded files via write enabled Default Servlet - CVE-2025-24813

* Wed Feb 19 2025 Cory McIntire <cory.mcintire@webpros.com> - 10.1.36-1
- EA-12722: Update ea-tomcat101 from v10.1.35 to v10.1.36

* Mon Feb 10 2025 Cory McIntire <cory.mcintire@webpros.com> - 10.1.35-1
- EA-12693: Update ea-tomcat101 from v10.1.34 to v10.1.35
- Add a check to ensure that, if one or more web applications are potentially vulnerable to CVE-2024-56337, the JVM has been configured to protect against the vulnerability and to configure the JVM correctly if not. Where one or more web applications are potentially vulnerable to CVE-2004-56337 and the JVM cannot be correctly configured or it cannot be confirmed that the JVM has been correctly configured, prevent the impacted web applications from starting.

* Tue Dec 10 2024 Cory McIntire <cory@cpanel.net> - 10.1.34-1
- EA-12606: Update ea-tomcat101 from v10.1.33 to v10.1.34
- CVE-2024-54677: Apache Tomcat: DoS in examples web application
- CVE-2024-50379: Apache Tomcat: RCE due to TOCTOU issue in JSP compilation

* Mon Nov 18 2024 Cory McIntire <cory@cpanel.net> - 10.1.33-1
- EA-12555: Update ea-tomcat101 from v10.1.30 to v10.1.33
- CVE-2024-52316: Apache Tomcat: Authentication bypass when using Jakarta Authentication API
- CVE-2024-52317: Apache Tomcat: Request/response mix-up with HTTP/2
- CVE-2024-52318: Apache Tomcat: Incorrect JSP tag recycling leads to XSS

* Tue Sep 17 2024 Cory McIntire <cory@cpanel.net> - 10.1.30-1
- EA-12394: Update ea-tomcat101 from v10.1.28 to v10.1.30

* Tue Aug 06 2024 Cory McIntire <cory@cpanel.net> - 10.1.28-1
- EA-12325: Update ea-tomcat101 from v10.1.26 to v10.1.28

* Thu Jul 18 2024 Cory McIntire <cory@cpanel.net> - 10.1.26-1
- EA-12290: Update ea-tomcat101 from v10.1.24 to v10.1.26

* Mon May 13 2024 Cory McIntire <cory@cpanel.net> - 10.1.24-1
- EA-12147: Update ea-tomcat101 from v10.1.20 to v10.1.24

* Wed Apr 10 2024 Cory McIntire <cory@cpanel.net> - 10.1.20-1
- EA-12081: Update ea-tomcat101 from v10.1.10 to v10.1.20

* Thu Mar 28 2024 Dan Muey <dan@cpanel.net> - 10.1.10-2
- ZC-11732: Add SSL and Port information. Clarify role in support and docs

* Mon Jul 31 2023 Julian Brown <julian.brown@cpanel.net> - 10.1.10-1
- ZC-11053: Initial Build

