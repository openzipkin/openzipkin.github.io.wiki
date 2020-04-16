Today, April 16, 2020, we celebrate 5 years since [Eirik Sletteberg](https://github.com/eirslett) clicked send on the pivotal [Moving Zipkin out in the open](https://groups.google.com/d/msg/zipkin-dev/hug_bWIqdLY/gli4Qe1RrQAJ) email. Below will discuss why this email was special, and how its spirit impacts us positively today. We'll review what OpenZipkin is and the major accomplishments of the last five years. We'll close with some recent developments in 2020.

If you want to chat with us about the project, we're always available on [Gitter](https://gitter.im/openzipkin/zipkin). If you are a fan, make sure you [star our main repository](https://github.com/openzipkin/zipkin/stargazers).

Without further adieu, let's talk about that email!

## Why was this email important?

Eirik and [Mick](https://github.com/michaelsembwever) worked on Zipkin at Finn.no at the time. They had responsibility to run their Zipkin site, but were dependent on Twitter to improve Zipkin. Zipkin was still managed by Twitter at the time, and their needs were different than the external community. For example, when Twitter switched internally from Cassandra onto a non-open source alternative, it resulted in neglect in the Cassandra component. This was a dilemma for those who had no access to the alternative, and desired to run Cassandra!

There were other differences in priority client side as well. For example, Twitter was originally a ruby on rails application and so its first tracing library was Ruby. When they moved to [Finagle](https://github.com/twitter/finagle) (Scala), the Ruby tracer became neglected despite external usage. Even sites that ran Finagle had other libraries to trace: two years before Eirik's email, [Kristof](https://github.com/kristofa) invented a Java tracing library [Brave](https://github.com/openzipkin/brave) to fill the gaps.

Differences continued into how projects run. For example, Twitter was operating largely as a mono repo and it was typical to build distributions from source (to deploy to Mesos/Aurora at the time). Outside Twitter, deployments were very different. Few used Mesos or Aurora, even if they used similar container technology like Docker. This meant end users had to individually build this Scala project from source, usually with some modifications, to ultimately turn it into something they could deploy.

These forces led to Eirik's email, and the culture of OpenZipkin that remains today. Sites owners want not just problems solved, but ownership to solve them. After some months of deliberation, Twitter decided to [get behind the community](https://groups.google.com/d/msg/zipkin-dev/fbOgEZpuQx4/QpQmCks_UoUJ). This resulted in effort on their part for both the external and internal migrations. For example, it required a major change to switch from a push to a pull model for Zipkin code deployments internally. Twitter deserve a lot of credit, not just for the initial code drop of Zipkin, but also several months of full time effort by [Adrian](https://github.com/adriancole/) to create Zipkin's new home and readjust internal processes towards that.

## What did OpenZipkin result in?
The "Moving Zipkin out in the open" email transformed into a new GitHub org [OpenZipkin](https://github.com/openzipkin). OpenZipkin committers are from different companies, usually volunteers who were at one point running a Zipkin site. No committer has more rights than another in OpenZipkin, and no company has more than two committers either. Committers routinely move in and out of focus as they switch roles or jobs, but the community itself behaves the same. While there are hundreds of contributors, we'll introduce the core team through some historical anecdotes.

For the last 5 years, OpenZipkin transformed the server experience. [Zoltán](https://github.com/abesto) reinvented our DevOps experience, leading to a Dockerized build, fully automated release process, Prometheus integration and our website. After the community decided collectively to use Java, Adrian (then at Pivotal) led a [Spring Boot](https://github.com/spring-projects/spring-boot) rewrite of the server. Later Adrian and [Rag](https://github.com/anuraaga) rewrote the I/O subsystems using the high performance [Armeria](https://github.com/line/armeria) library. Meanwhile, we wanted cross language support to be excellent. The core team painstakingly reverse engineered and documented the [B3 header format](https://github.com/openzipkin/b3-propagation) as well the historical Thrift data format. Then, OpenZipkin created the most widely supported tracing format [Zipkin v2](https://github.com/openzipkin/zipkin-api/blob/master/zipkin2-api.yaml) and a simplified 'b3' single header format. The UI was refreshed two times, first by Eirik, who converted it into pure Javascript, then by [Raja](https://github.com/zeagord) who renovated it further. Most recently, [Igarashi](https://github.com/tacigar) from [LINE](https://engineering.linecorp.com/) rewrote the UI with support from [Huy](https://github.com/huydx), while [Seo-yeon](https://github.com/syleeeee) (also from LINE) led a [website](https://zipkin.io/) and logo refresh.

<img height="200" alt="logo" src="https://github.com/openzipkin/openzipkin.github.io/blob/master/public/img/logo_png/zipkin_horizontal.png">

Instrumentation side was a similar combination of overhaul and new. With [Jordi](https://github.com/jcarres-mdsol) on point, folks at Medidata re-owned the abandoned [zipkin-ruby](https://github.com/openzipkin/zipkin-ruby). [PH](https://github.com/fedj) at Criteo donated [zipkin4net](https://github.com/openzipkin/zipkin4net), something later also re-owned also by Medidata. Eirik created [zipkin-js](https://github.com/openzipkin/zipkin-js) currently led by [José Carlos](https://github.com/jcchavezs). José Carlos invented [zipkin-php](https://github.com/openzipkin/zipkin-php) and co-leads [zipkin-go](https://github.com/openzipkin/zipkin-go) invented by [Bas](https://github.com/basvanbeek). Kristof retired from [Brave](https://github.com/openzipkin/brave), but it's in good hands you'll see Adrian, [Jorge](https://github.com/jeqo), [Jorg](https://github.com/jorgheymans) and Rag ever present on Java tracing. Incidentally, Brave is the most starred distributed-tracing client library on GitHub today!

We also have deep integrations run by the community. Kafka is not just a traced technology, but also a transport to move traces. There are too many to thank, but notably Jorge leads all things Kafka for us. [Tommy](https://github.com/shakuzen) weaved in our RabbitMQ integration. Cassandra remains an solid storage option, particularly high throughput sites. Mick and [Lance](https://github.com/llinder) are behind most of the thought work there. Elasticsearch support has been a continual effort, created and endured even today by Rag. Rag also co-leads [zipkin-gcp](https://github.com/openzipkin/zipkin-gcp/) with the Spring Cloud GCP team at Google, as well [zipkin-aws](https://github.com/openzipkin/zipkin-aws/) originally created by Lance and [Brian](https://github.com/devinsba).

Being a community is more than code. We get together with end users and conferences, and we also hold workshops and pow-wows. One fun fact is that Tokyo is the site of the [first Zipkin user group in the world](https://zipkin.connpass.com/), led by [Maki-san](https://github.com/making). Japan is a center for Zipkin, including LINE, who we often meet with.

We've had meetups in other places, too [Apache SkyWalking](https://skywalking.apache.org/) team held the first Zipkin meetup in China. Plus, not only did we get to see service graphs that look like noodles, we got to eat them, too!

<img height="200" alt="skywalking" src="https://user-images.githubusercontent.com/64215/79455389-5fee0f80-801f-11ea-9888-ba30266ec231.jpg">
<img height="200" alt="skywalking dinner" src="https://user-images.githubusercontent.com/64215/79455124-f53cd400-801e-11ea-9f0a-c230ec07fbba.jpg">

Pow-wows are a special meeting, typically at an end user site. We spend long days on technical topics everyone is interested in, and enjoy the time between topics.

Here's a pow-wow in Fukuoka along with [Jason from Haystack](https://github.com/bulicekj). A major contributor [Koji](https://github.com/kojilin) from LINE organized this so we have a place to hash out some technical problems face to face.

<img height="200" alt="fukuoka" src="https://user-images.githubusercontent.com/64215/79439016-e4806400-8006-11ea-89e9-37f79e68ba85.jpg">

Expedia also welcomed the core team, and not yet core team like [Daniele](https://github.com/drolando) to a Haystack+Zipkin pow-wow in Delhi:

<img height="200" alt="pow-wow expedia" src="https://user-images.githubusercontent.com/64215/79433572-dda22300-7fff-11ea-878f-dc2318ba40e3.jpg">

Other times, they are informal gatherings with near zero planning, such as this time in Sitges (Catalonia):

<img height="200" alt="pow-wow sitges" src="https://user-images.githubusercontent.com/64215/79434483-0971d880-8001-11ea-8614-fe548664425b.jpg">

We also run or join other people's working groups, such as [Naver Pinpoint](https://github.com/naver/pinpoint) (well deserved dinner on the left!). This lets us not not only learn from the hosts, but learn from other smart friends they invite such as [Jaana](https://github.com/rakyll) (holding the camera) and [William](https://github.com/autoletics/) (furiously studying here). As you'll notice Karaoke is a trend.

<img height="200" alt="naver" src="https://user-images.githubusercontent.com/64215/79437536-e2b5a100-8004-11ea-8418-e9a615abe4d1.jpg">
<img height="200" alt="naver karaoke" src="https://user-images.githubusercontent.com/64215/79435993-e7795580-8002-11ea-9609-7e89c4460a32.jpg">

You can read more about our pow-wows and workshops [here](https://github.com/openzipkin/openzipkin.github.io/wiki/Workshops).

Beyond face-to-face, these last 5 years transformed our support model from google groups and 7 accounts on IRC in 2015 to an online community of over 2000 on [Gitter](https://gitter.im/openzipkin/zipkin). Jorg is on constant watch for issues, recently getting us under 200 on our main repo (which has had over 3000 issues to date!). Jorg and Tommy also keep a keen eye on our docs, to help ensure they are readable by those who read docs :D 

To sum it up, Zipkin is constantly refreshed by friends who support and mentor each other: the site-centric spirit is as real today as when it started 5 years ago.

## What's new this year

There's always a lot going on, and most of the highlights you can find out via [Twitter](https://twitter.com/zipkinproject) or watching projects of interest. Here's a few neat things you might have missed!

### New Committer

The [European Commission](https://ec.europa.eu/) is a Zipkin site whose tracing team operates from Brussels. While this is a relatively new site, its lead [Jorg Heymans](https://github.com/jorgheymans) is no stranger to Zipkin. Jorg began contributing nearly 3 years ago, starting in the Brave (java tracer) project, but eventually working on the server as well. He's contributed to boring and exciting features, from documentation and spring XML to gRPC and Kafka Streams. He helped us slim down the server build by replumbing the entire logging infrastructure. Recently, you'll notice our issues list is a lot smaller. Despite having 3000 issues contributed since the beginning of Zipkin, less than 200 remain with huge thanks to Jorg and his thoughtful responses.

You can see the formal invitation of Jorg to the core team [here](https://groups.google.com/d/msg/zipkin-dev/LfXyuVkSTSI/pk5-RrjODwAJ)

### New UI

As of version [2.20](https://github.com/openzipkin/zipkin/releases/tag/2.20.0) Lens became the new default UI for Zipkin, replacing the "[classic](https://github.com/openzipkin-attic/zipkin-classic)" UI. We noticed many haven't updated yet, so take a look!

Below is a real trace from Yelp on the most recent version of Zipkin's new (Lens) UI: 
<img height="200" alt="Lens" src="https://user-images.githubusercontent.com/193792/79452387-5f865200-7fe8-11ea-82f5-04f438b63974.png">  


<img height="200" alt="Lens dependencies" src="https://user-images.githubusercontent.com/193792/79454012-cc025080-7fea-11ea-9fc9-37773bab5f5d.png">


While [Igarashi](https://github.com/tacigar) spent over a year developing the [Lens] UI (based on an internal UI at [LINE](https://engineering.linecorp.com/)), it is now a team project. You'll see many contributions by co-lead [Rag](https://github.com/anuraaga), as well sporadic contributions by volunteers with something to add.

### Project Updates

* [brave](https://github.com/openzipkin/brave/releases/tag/5.11.2) (Java) has new apis for Baggage (request scoped properties)
* [zipkin](https://github.com/openzipkin/zipkin/releases/tag/2.21.1) has new settings for Trace Archival and Dynamic Elasticsearch credentials
* [zipkin4net](https://github.com/openzipkin/zipkin4net) added messaging support
* [zipkin-aws](https://github.com/openzipkin/zipkin-aws/releases/tag/0.21.0) remodeled sdkv2 support into a single span per AWS call
* [zipkin-js](https://github.com/openzipkin/zipkin-js/releases/tag/v0.21.0) dropped support for nodejs 8 and added aws-sqs transport
* [zipkin-ruby](https://github.com/openzipkin/zipkin-ruby/blob/master/CHANGELOG.md) added messaging support and Faraday 1.x

