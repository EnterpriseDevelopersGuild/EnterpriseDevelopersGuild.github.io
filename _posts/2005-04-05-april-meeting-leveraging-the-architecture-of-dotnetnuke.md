---
title: "April Meeting: Leveraging the Architecture of DotNetNuke"
date: 2005-04-05 18:00:00 -0400
categories:
  - "Meetings"
tags:
  - "Dan Thyer"
  - "Daniel Wilson"
  - "Logical Advantage"
meeting:
  date: "2005-04-05"
  speakers:
    - "Dan Thyer"
    - "Daniel Wilson"
  sponsor: "Logical Advantage"
---

Join us Tuesday, April 5, at 6 PM for a presentation on leveraging the architecture of DotNetNuke in your .NET applications. DotNetNuke (www.dotnetnuke.com) is a widely used open source ASP.NET portal application framework. The designers of the application did a great job with designing the application with a robust n-tier architecture that has components that can be used for almost any dot net application. Dan Thyer, CTO of Logical Advantage, will give an overview of the functionality and the n-tier architecture of DotNetNuke. Daniel Wilson, Web Developer of Shurtape, will drill into the details of the Data Access Layer, DAL and the Custom Business Object Layer, CBO. Finally, Dan Thyer will talk about the Caching Layer and how his team leveraged the n-tier architecture of DotNetNuke on a website for Shurtape.

Topics covered will include:

**DAL – Data Access Layer**  
DotNetNuke has a Data Access Layer, DAL, which uses a provider model also called a Factory Design Pattern. The design uses abstract class with a method declared for each method that must be exposed by the database access classes. For each database there is a provider which implements the database specific code to perform each of the operations in the abstract class. Abstract classes are used instead of interfaces because interfaces are immutable and do not lend themselves to versioning.

**CBO - Custom Business Object**  
DotNetNuke has a Custom Business Object Layer, CBO, which hydrates objects. The class has a function to hydrate a single object and one for hydrating a collection of objects into an ArrayList. The class that it hydrates must have properties identically named with the field names in the database and must be consistent with the datatype. It uses reflection to fill the object with data, but caches the structure so that next time it does not have to take the expensive reflection hit.

**Caching Layer**  
DotNetNuke has a Caching Layer which has simple methods to save, retrieve, and destroy the cache.

**Putting it all Together**  
Having the n-tiers makes bolting on functionality a snap. For example, most of our objects infrequently get updated and so we use the Caching Layer to cache those objects. Our code first checks the cache to see if the object already exists in the cache and if it does not already exist then it uses the DAL and COB layers to build the object and save it in the cache for the next time. The methods used to update the underlining database data also destroy the cache. Reading the data again will rebuild the cache. Some people call this "Lazy Loading" the cache, because you are only building the cache when the objects are used. Incorporating the cache was extremely easy because of the n-tier architecture and it made the application perform lightening fast with a minimal amount of database hits.

The meeting is sponsored by Dan Thyer at Logical Advantage, LLC.

**About Logical Advantage, LLC**  
Logical Advantage, LLC is an information technology (IT) consulting firm dedicated to providing the highest quality, cost effective custom software development services, delivering a broad range of business consulting and outsourcing services. Logical Advantage is a proud member of The Logical Group, a strategic partnership with The Logical Choice, Inc., a twenty-year old Value Added Reseller headquartered in Charlotte, North Carolina.

**About ShurTape Technologies LLC**  
ShurTape Technologies, LLC a Hickory, NC based world leading manufacturer of commodity, industrial grade and specialty adhesive tapes specializing in a wide range of quality paper masking, polypropylene, coated vinyl, metalized cloth and duct tape. ShurTape Technologies LLC is headquartered in Hickory, NC.

*Restored from the [Internet Archive](https://web.archive.org/web/20120125152411/http://archive.developersguild.org/Default.aspx?tabid=32&Event=71). Registration details, contact information, and old links were left out.*
