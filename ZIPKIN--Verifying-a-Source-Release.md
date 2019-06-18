1.  <span>[ZIPKIN](index.html)</span>
2.  <span>[Home](Home_91554412.html)</span>
3.  <span>[Release process](Release-process_93323986.html)</span>

<span id="title-text"> ZIPKIN : Verifying a Source Release </span>
==================================================================

Created by <span class="author"> Adrian Cole</span>, last modified on Feb 19, 2019

The Zipkin team have duties to verify a release before giving a +1, 0 or -1 decision on a vote thread. Here's a summary taken from <a href="https://dubbo.incubator.apache.org/en-us/blog/prepare-an-apache-release.html" class="external-link">Dubbo's documentation</a>.

WORK IN PROGRESS
----------------

Note that some of this is allowed to be automated with scripts. This is overly verbose while we figure out what is required to be done manually vs what is allowed to be automated.

**
**

**Note brave-karaf 0.1.2 was a practice release for ASF process, and we don't plan to largely advertise it to end users.**

Overview
--------

The voting process is initiated by the release manager (RM), including some vital details needed for others to audit it. Members of the PPMC should be able to use these details towards a confidence decision expressed as a vote. Here are the crucial details:

-   The source distribution, in <span><a href="https://dist.apache.org/repos/dist/dev/incubator/zipkin/PROJECT_NAME/VERSION/apache-zipkin-PROJECT_NAME-incubating-VERSION-source-release.zip" class="uri" class="external-link">https://dist.apache.org/repos/dist/dev/incubator/zipkin/PROJECT_NAME/VERSION/apache-zipkin-PROJECT_NAME-incubating-VERSION-source-release.zip</a></span>
    -   <span>There are also two additional files ending in
        </span>
        -   <span>asc - GPG signature of who released the zip</span><span>
            </span>
        -   <span><span>sha512 - shasum used to verify the zip</span> is in-tact
            </span>
-   The Git release tag, like <span><a href="https://github.com/apache/incubator-zipkin-brave-karaf/tree/v0.1.2" class="uri" class="external-link">https://github.com/apache/incubator-zipkin-brave-karaf/tree/v0.1.2</a></span>
-   <span>The Git SHA that release tag points (40 lowerhex characters)</span>
-   <span>The GPG key ID of who staged the distribution (last 8 upperhex characters)</span>

Prerequisites
-------------

To validate a release, you need a few tools installed and working, notably java, svn, shasum and gpg. Even if automation performs these steps, you should still have these tools operable. Note that setting this stuff up applies to all Apache projects, not just Zipkin.

### Workspace setup

It is easier to validate releases with a local checkout of the dev area of zipkin. Below uses svn to grab the base directory

**svn ci**

``` syntaxhighlighter-pre
$ svn co https://dist.apache.org/repos/dist/dev/incubator/zipkin zipkin-dev
```

### GPG import

<span>gpg is the more important tool to setup. Once you have it installed, you need to import the KEYS file. As contributors change over time, you may have to re-import occasionally. Here's an example command to do that.</span>

**gpg key import**

``` syntaxhighlighter-pre
$ cd /path/to/zipkin-dev
$ gpg --import KEYS
```

Verification Process
--------------------

### Step 1: update your dev workspace so that you can see latest

**svn update**

``` syntaxhighlighter-pre
$ cd /path/to/zipkin-dev/PROJECT_NAME
$ svn up
$ cd VERSION
```

Here's an actual example

**svn update**

``` syntaxhighlighter-pre
$ cd ~/oss/dev-zipkin/brave-karaf/
$ svn up
Updating '.':
At revision 32435.
$ cd 0.1.2/
```

### Step 2: verify only the zip, <span><span>sha512 and asc files exist and have the correct naming convention</span></span>

<span><span>Naming conventions are important, and presence of only the expected files helps reduce the commands needed further. Please inspect that there are only three files and they all have the prefix apache-zipkin-PROJECT\_NAME-incubating-VERSION-source-release</span></span>

-   <span><span>.zip - the source release itself</span></span>
-   <span><span>.zip.sha512 - the shasum of the zip</span></span>
-   <span><span>.zip.asc - the signature of the zip
    </span></span>

### Step 3: verify the <span><span>sha512</span></span>

The <span><span>sha512</span></span> file helps ensure the distribution is in-tact. You will run shasum on your own to verify this.

**shasum**

``` syntaxhighlighter-pre
$ shasum -c *sha512
```

Here's an actual example

**shasum**

``` syntaxhighlighter-pre
$ shasum -c *sha512
apache-zipkin-brave-karaf-incubating-0.1.2-source-release.zip: OK
```

### Step 4: verify the asc

The asc file can help you decide if the person who said they signed the distribution actually signed the distribution. The gpg command validates this for you.

**gpg --verify**

``` syntaxhighlighter-pre
$ gpg --verify *asc *zip
```

Here's an actual example. You'd compare the last characters of the RSA  ID with those in the release email

**gpg --verify**

``` syntaxhighlighter-pre
$ gpg --verify *asc *zip
gpg: Signature made Sun Feb 10 21:50:31 2019 +08
gpg:                using RSA key EB71C927DE0CB01B78DFE08DCB891D31BB67A050
gpg: Good signature from "Adrian Cole <adriancole@apache.org>" [ultimate]
```

### Step 5: verify the zip contains a valid source distribution

Now you know the zip itself is good, unzip it to a temp directory to inspect the contents. It should contain the following:

-   Base directory with the convention <span><span>PROJECT\_NAME</span></span>-VERSION
-   DISCLAIMER mentions it is an incubating project

-   LICENSE is the Apache License v2.0

-   NOTICE mentions The Apache Software Foundation
-   There are source files (ex .java), build files (ex pom.xml), but no binaries (ex .jar)

-   All files has standard ASF License header

-   Can compile from source (ex ./mvnw compile)

-   Can run unit tests (ex ./mvnw test)

### Step 6: verify the commit mentioned is the same as the release tag

Use the git log command against the commit to verify the hash mentioned is the same as the email

**git verify tag**

``` syntaxhighlighter-pre
$ cd /path/to/PROJECT_REPO
$ git log vVERSION -1
```

Here's an actual example. You'd compare the commit with that in the release email

**git verify tag**

``` syntaxhighlighter-pre
$ cd ~/oss/incubator-zipkin-brave-karaf
$ git log v0.1.2 -1
commit 31545805a55dbe5e495403d84172fc865a4935e0 (HEAD, tag: v0.1.2)
Author: Adrian Cole <acole@pivotal.io>
Date:   Sun Feb 10 12:00:03 2019 +0800

    [maven-release-plugin] prepare release v0.1.2
```

### Step 7: verify the zip was built from the release tag

The following steps will ensure the zip you just verified came from the release tag. While it may not be possible to build in a way that matches the exact shasum, you should be able to verify the contents are the same.

**package unzip and diff**

``` syntaxhighlighter-pre
$ cd /path/to/PROJECT_REPO
$ git checkout vVERSION
$ mvn -N io.takari:maven:wrapper
$ ./mvnw clean package -q -DskipTests -Papache-release
$ cd /tmp
$ mkdir -p PROJECT_NAME/VERSION/built
$ cd PROJECT_NAME/VERSION/built
$ unzip -q /path/to/PROJECT_REPO/target/*zip
$ cd ..
$ mkdir release
$ cd release
$ unzip -q /path/to/zipkin-dev/PROJECT_NAME/VERSION/*zip
$ cd ..
$ diff -r built release
```

Here's an actual run

**package unzip and diff**

``` syntaxhighlighter-pre
$ cd ~/oss/incubator-zipkin-brave-karaf/
$ git checkout v0.1.2
$ ./mvnw clean package -q -DskipTests -Papache-release
$ cd /tmp
$ mkdir -p brave-karaf/0.1.2/built
$ cd brave-karaf/0.1.2/built
$ unzip -q ~/oss/incubator-zipkin-brave-karaf/target/*zip
$ cd ..
$ mkdir release
$ cd release
$ unzip -q /Users/acole/oss/dev-zipkin/brave-karaf/0.1.2/apache-zipkin-brave-karaf-incubating-0.1.2-source-release.zip
$ cd ..
$ diff -r built release
```

### Step 8: respond to the mail thread

If all the above succeeded, you can answer in confidence the release was what it said it was!

Document generated by Confluence on Jun 18, 2019 18:50

[Atlassian](http://www.atlassian.com/)
