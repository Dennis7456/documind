import React, { useState, useEffect, useContext } from 'react';
import { useNavigate } from 'react-router-dom';
import { AuthContext } from '../contexts/AuthContext';
import { DocumentContext } from '../contexts/DocumentContext';
import { NotificationContext } from '../contexts/NotificationContext';
import { motion, AnimatePresence } from 'framer-motion';
import { 
  FileText, Upload, Search, Settings, User, 
  BarChart2, Clock, AlertCircle, CheckCircle, 
  Trash2, Download, Eye, MessageSquare, Plus
} from 'lucide-react';

// UI Components
import { Button } from '../components/ui/button';
import { Card, CardContent, CardDescription, CardFooter, CardHeader, CardTitle } from '../components/ui/card';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '../components/ui/tabs';
import { Input } from '../components/ui/input';
import { Badge } from '../components/ui/badge';
import { Progress } from '../components/ui/progress';
import { Skeleton } from '../components/ui/skeleton';
import { Avatar, AvatarFallback, AvatarImage } from '../components/ui/avatar';
import { Separator } from '../components/ui/separator';
import { ScrollArea } from '../components/ui/scroll-area';
import { 
  DropdownMenu, 
  DropdownMenuContent, 
  DropdownMenuItem, 
  DropdownMenuLabel, 
  DropdownMenuSeparator, 
  DropdownMenuTrigger 
} from '../components/ui/dropdown-menu';
import { Dialog, DialogContent, DialogDescription, DialogFooter, DialogHeader, DialogTitle, DialogTrigger } from '../components/ui/dialog';
import { Alert, AlertDescription, AlertTitle } from '../components/ui/alert';

// Custom Components
import DocumentUpload from '../components/document/DocumentUpload';
import QueryInterface from '../components/ai/QueryInterface';

// Charts
import {
  AreaChart,
  Area,
  BarChart,
  Bar,
  PieChart,
  Pie,
  Cell,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  ResponsiveContainer
} from 'recharts';

const Dashboard = () => {
  const navigate = useNavigate();
  const { user, isAuthenticated, logout } = useContext(AuthContext);
  const { documents, fetchDocuments, deleteDocument, processingDocuments } = useContext(DocumentContext);
  const { showNotification } = useContext(NotificationContext);
  
  const [activeTab, setActiveTab] = useState('overview');
  const [searchQuery, setSearchQuery] = useState('');
  const [selectedDocument, setSelectedDocument] = useState(null);
  const [isLoading, setIsLoading] = useState(true);
  const [showUploadDialog, setShowUploadDialog] = useState(false);
  const [showChatDialog, setShowChatDialog] = useState(false);
  const [usageStats, setUsageStats] = useState({
    documentsUsed: 0,
    documentsLimit: 0,
    queriesUsed: 0,
    queriesLimit: 0,
    storageUsed: 0,
    storageLimit: 0
  });

  // Mock data for charts
  const activityData = [
    { name: 'Mon', uploads: 4, queries: 8 },
    { name: 'Tue', uploads: 3, queries: 12 },
    { name: 'Wed', uploads: 5, queries: 15 },
    { name: 'Thu', uploads: 2, queries: 10 },
    { name: 'Fri', uploads: 6, queries: 18 },
    { name: 'Sat', uploads: 1, queries: 5 },
    { name: 'Sun', uploads: 0, queries: 3 }
  ];

  const documentTypeData = [
    { name: 'PDF', value: 65 },
    { name: 'DOCX', value: 20 },
    { name: 'TXT', value: 10 },
    { name: 'XLSX', value: 5 }
  ];

  const COLORS = ['#0088FE', '#00C49F', '#FFBB28', '#FF8042'];

  useEffect(() => {
    if (!isAuthenticated) {
      navigate('/login');
      return;
    }

    const loadDashboardData = async () => {
      setIsLoading(true);
      try {
        await fetchDocuments();
        
        // Fetch user subscription and usage data
        // This would be a real API call in production
        setUsageStats({
          documentsUsed: documents.length,
          documentsLimit: 50,
          queriesUsed: 87,
          queriesLimit: 500,
          storageUsed: 156.7,
          storageLimit: 1250
        });
      } catch (error) {
        console.error('Error loading dashboard data:', error);
        showNotification('Error loading dashboard data', 'error');
      } finally {
        setIsLoading(false);
      }
    };

    loadDashboardData();
  }, [isAuthenticated, navigate, fetchDocuments]);

  const filteredDocuments = documents.filter(doc => 
    doc.filename.toLowerCase().includes(searchQuery.toLowerCase())
  );

  const handleDocumentClick = (document) => {
    setSelectedDocument(document);
  };

  const handleDeleteDocument = async (id) => {
    try {
      await deleteDocument(id);
      showNotification('Document deleted successfully', 'success');
      if (selectedDocument && selectedDocument.id === id) {
        setSelectedDocument(null);
      }
    } catch (error) {
      console.error('Error deleting document:', error);
      showNotification('Error deleting document', 'error');
    }
  };

  const handleUploadComplete = () => {
    setShowUploadDialog(false);
    fetchDocuments();
    showNotification('Document uploaded successfully', 'success');
  };

  const formatFileSize = (bytes) => {
    if (bytes < 1024) return bytes + ' B';
    else if (bytes < 1048576) return (bytes / 1024).toFixed(1) + ' KB';
    else return (bytes / 1048576).toFixed(1) + ' MB';
  };

  const formatDate = (dateString) => {
    const options = { year: 'numeric', month: 'short', day: 'numeric' };
    return new Date(dateString).toLocaleDateString(undefined, options);
  };

  const getStatusColor = (status) => {
    switch (status) {
      case 'completed': return 'bg-green-500';
      case 'processing': return 'bg-blue-500';
      case 'pending': return 'bg-yellow-500';
      case 'failed': return 'bg-red-500';
      default: return 'bg-gray-500';
    }
  };

  const getStatusIcon = (status) => {
    switch (status) {
      case 'completed': return <CheckCircle className="h-4 w-4 text-green-500" />;
      case 'processing': return <Clock className="h-4 w-4 text-blue-500" />;
      case 'pending': return <Clock className="h-4 w-4 text-yellow-500" />;
      case 'failed': return <AlertCircle className="h-4 w-4 text-red-500" />;
      default: return <FileText className="h-4 w-4 text-gray-500" />;
    }
  };

  return (
    <div className="flex flex-col min-h-screen bg-gray-50 dark:bg-gray-900">
      {/* Header */}
      <header className="sticky top-0 z-30 w-full bg-white dark:bg-gray-800 shadow-sm">
        <div className="container mx-auto px-4 py-3 flex items-center justify-between">
          <div className="flex items-center space-x-2">
            <FileText className="h-6 w-6 text-blue-600 dark:text-blue-400" />
            <h1 className="text-xl font-bold text-gray-900 dark:text-white">DocuMind</h1>
          </div>
          
          <div className="flex items-center space-x-4">
            <Button 
              variant="outline" 
              size="sm" 
              className="hidden md:flex items-center gap-2"
              onClick={() => setShowUploadDialog(true)}
            >
              <Upload className="h-4 w-4" />
              Upload
            </Button>
            
            <DropdownMenu>
              <DropdownMenuTrigger asChild>
                <Button variant="ghost" size="icon" className="rounded-full">
                  <Avatar className="h-8 w-8">
                    <AvatarImage src={user?.profileImage} alt={user?.username} />
                    <AvatarFallback>{user?.username?.charAt(0).toUpperCase()}</AvatarFallback>
                  </Avatar>
                </Button>
              </DropdownMenuTrigger>
              <DropdownMenuContent align="end">
                <DropdownMenuLabel>My Account</DropdownMenuLabel>
                <DropdownMenuSeparator />
                <DropdownMenuItem onClick={() => navigate('/profile')}>
                  <User className="mr-2 h-4 w-4" />
                  Profile
                </DropdownMenuItem>
                <DropdownMenuItem onClick={() => navigate('/settings')}>
                  <Settings className="mr-2 h-4 w-4" />
                  Settings
                </DropdownMenuItem>
                <DropdownMenuSeparator />
                <DropdownMenuItem onClick={logout}>
                  Logout
                </DropdownMenuItem>
              </DropdownMenuContent>
            </DropdownMenu>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="flex-1 container mx-auto px-4 py-6">
        <Tabs value={activeTab} onValueChange={setActiveTab} className="space-y-4">
          <div className="flex items-center justify-between">
            <TabsList>
              <TabsTrigger value="overview" className="flex items-center gap-2">
                <BarChart2 className="h-4 w-4" />
                Overview
              </TabsTrigger>
              <TabsTrigger value="documents" className="flex items-center gap-2">
                <FileText className="h-4 w-4" />
                Documents
              </TabsTrigger>
              <TabsTrigger value="chat" className="flex items-center gap-2">
                <MessageSquare className="h-4 w-4" />
                AI Chat
              </TabsTrigger>
            </TabsList>
            
            <div className="flex items-center space-x-2">
              <div className="relative">
                <Search className="absolute left-2.5 top-2.5 h-4 w-4 text-gray-500 dark:text-gray-400" />
                <Input
                  type="search"
                  placeholder="Search..."
                  className="pl-8 w-[200px] md:w-[300px]"
                  value={searchQuery}
                  onChange={(e) => setSearchQuery(e.target.value)}
                />
              </div>
              <Button 
                onClick={() => setShowUploadDialog(true)}
                className="flex items-center gap-2"
              >
                <Plus className="h-4 w-4" />
                New Document
              </Button>
            </div>
          </div>

          {/* Overview Tab */}
          <TabsContent value="overview" className="space-y-4">
            {isLoading ? (
              <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                {[1, 2, 3].map((i) => (
                  <Card key={i} className="overflow-hidden">
                    <CardHeader className="pb-2">
                      <Skeleton className="h-4 w-1/2" />
                      <Skeleton className="h-8 w-3/4" />
                    </CardHeader>
                    <CardContent>
                      <Skeleton className="h-[180px] w-full" />
                    </CardContent>
                  </Card>
                ))}
              </div>
            ) : (
              <>
                {/* Usage Stats */}
                <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                  <Card>
                    <CardHeader className="pb-2">
                      <CardTitle className="text-sm font-medium text-gray-500 dark:text-gray-400">
                        Document Usage
                      </CardTitle>
                      <div className="flex items-end justify-between">
                        <div>
                          <span className="text-2xl font-bold">
                            {usageStats.documentsUsed}
                          </span>
                          <span className="text-sm text-gray-500 dark:text-gray-400 ml-1">
                            / {usageStats.documentsLimit}
                          </span>
                        </div>
                        <Badge variant={usageStats.documentsUsed / usageStats.documentsLimit > 0.8 ? "destructive" : "outline"}>
                          {Math.round((usageStats.documentsUsed / usageStats.documentsLimit) * 100)}%
                        </Badge>
                      </div>
                    </CardHeader>
                    <CardContent>
                      <Progress 
                        value={(usageStats.documentsUsed / usageStats.documentsLimit) * 100} 
                        className="h-2"
                      />
                    </CardContent>
                  </Card>
                  
                  <Card>
                    <CardHeader className="pb-2">
                      <CardTitle className="text-sm font-medium text-gray-500 dark:text-gray-400">
                        Query Usage
                      </CardTitle>
                      <div className="flex items-end justify-between">
                        <div>
                          <span className="text-2xl font-bold">
                            {usageStats.queriesUsed}
                          </span>
                          <span className="text-sm text-gray-500 dark:text-gray-400 ml-1">
                            / {usageStats.queriesLimit}
                          </span>
                        </div>
                        <Badge variant={usageStats.queriesUsed / usageStats.queriesLimit > 0.8 ? "destructive" : "outline"}>
                          {Math.round((usageStats.queriesUsed / usageStats.queriesLimit) * 100)}%
                        </Badge>
                      </div>
                    </CardHeader>
                    <CardContent>
                      <Progress 
                        value={(usageStats.queriesUsed / usageStats.queriesLimit) * 100} 
                        className="h-2"
                      />
                    </CardContent>
                  </Card>
                  
                  <Card>
                    <CardHeader className="pb-2">
                      <CardTitle className="text-sm font-medium text-gray-500 dark:text-gray-400">
                        Storage Usage
                      </CardTitle>
                      <div className="flex items-end justify-between">
                        <div>
                          <span className="text-2xl font-bold">
                            {usageStats.storageUsed.toFixed(1)}
                          </span>
                          <span className="text-sm text-gray-500 dark:text-gray-400 ml-1">
                            / {usageStats.storageLimit} MB
                          </span>
                        </div>
                        <Badge variant={usageStats.storageUsed / usageStats.storageLimit > 0.8 ? "destructive" : "outline"}>
                          {Math.round((usageStats.storageUsed / usageStats.storageLimit) * 100)}%
                        </Badge>
                      </div>
                    </CardHeader>
                    <CardContent>
                      <Progress 
                        value={(usageStats.storageUsed / usageStats.storageLimit) * 100} 
                        className="h-2"
                      />
                    </CardContent>
                  </Card>
                </div>

                {/* Charts */}
                <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                  <Card>
                    <CardHeader>
                      <CardTitle>Weekly Activity</CardTitle>
                      <CardDescription>Document uploads and AI queries</CardDescription>
                    </CardHeader>
                    <CardContent>
                      <ResponsiveContainer width="100%" height={300}>
                        <BarChart data={activityData}>
                          <CartesianGrid strokeDasharray="3 3" />
                          <XAxis dataKey="name" />
                          <YAxis />
                          <Tooltip />
                          <Legend />
                          <Bar dataKey="uploads" fill="#8884d8" name="Uploads" />
                          <Bar dataKey="queries" fill="#82ca9d" name="Queries" />
                        </BarChart>
                      </ResponsiveContainer>
                    </CardContent>
                  </Card>
                  
                  <Card>
                    <CardHeader>
                      <CardTitle>Document Types</CardTitle>
                      <CardDescription>Distribution by file format</CardDescription>
                    </CardHeader>
                    <CardContent className="flex justify-center">
                      <ResponsiveContainer width="100%" height={300}>
                        <PieChart>
                          <Pie
                            data={documentTypeData}
                            cx="50%"
                            cy="50%"
                            labelLine={false}
                            outerRadius={80}
                            fill="#8884d8"
                            dataKey="value"
                            label={({ name, percent }) => `${name} ${(percent * 100).toFixed(0)}%`}
                          >
                            {documentTypeData.map((entry, index) => (
                              <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                            ))}
                          </Pie>
                          <Tooltip />
                          <Legend />
                        </PieChart>
                      </ResponsiveContainer>
                    </CardContent>
                  </Card>
                </div>

                {/* Recent Activity */}
                <Card>
                  <CardHeader>
                    <CardTitle>Recent Activity</CardTitle>
                    <CardDescription>Your latest document interactions</CardDescription>
                  </CardHeader>
                  <CardContent>
                    <ScrollArea className="h-[300px]">
                      <div className="space-y-4">
                        {documents.slice(0, 5).map((doc) => (
                          <div key={doc.id} className="flex items-start space-x-4 p-2 rounded-lg hover:bg-gray-100 dark:hover:bg-gray-800">
                            <div className={`p-2 rounded-full ${getStatusColor(doc.processing_status)}`}>
                              <FileText className="h-4 w-4 text-white" />
                            </div>
                            <div className="flex-1 space-y-1">
                              <p className="font-medium">{doc.filename}</p>
                              <div className="flex items-center text-sm text-gray-500 dark:text-gray-400">
                                <span>{formatDate(doc.upload_date)}</span>
                                <span className="mx-2">•</span>
                                <span>{formatFileSize(doc.file_size)}</span>
                              </div>
                            </div>
                            <Badge variant={doc.processing_status === 'completed' ? 'success' : doc.processing_status === 'failed' ? 'destructive' : 'secondary'}>
                              {doc.processing_status}
                            </Badge>
                          </div>
                        ))}
                      </div>
                    </ScrollArea>
                  </CardContent>
                  <CardFooter>
                    <Button variant="outline" className="w-full" onClick={() => setActiveTab('documents')}>
                      View All Documents
                    </Button>
                  </CardFooter>
                </Card>
              </>
            )}
          </TabsContent>

          {/* Documents Tab */}
          <TabsContent value="documents" className="space-y-4">
            {isLoading ? (
              <div className="grid grid-cols-1 gap-4">
                {[1, 2, 3].map((i) => (
                  <Card key={i}>
                    <CardContent className="p-6">
                      <div className="flex items-center space-x-4">
                        <Skeleton className="h-12 w-12 rounded-full" />
                        <div className="space-y-2">
                          <Skeleton className="h-4 w-[250px]" />
                          <Skeleton className="h-4 w-[200px]" />
                        </div>
                      </div>
                    </CardContent>
                  </Card>
                ))}
              </div>
            ) : (
              <div className="grid grid-cols-1 lg:grid-cols-3 gap-4">
                {/* Document List */}
                <div className="lg:col-span-1">
                  <Card className="h-full">
                    <CardHeader>
                      <CardTitle>Your Documents</CardTitle>
                      <CardDescription>
                        {filteredDocuments.length} document{filteredDocuments.length !== 1 ? 's' : ''}
                      </CardDescription>
                    </CardHeader>
                    <CardContent>
                      <ScrollArea className="h-[calc(100vh-300px)]">
                        <div className="space-y-2">
                          {filteredDocuments.length > 0 ? (
                            filteredDocuments.map((doc) => (
                              <div
                                key={doc.id}
                                className={`p-3 rounded-lg cursor-pointer transition-colors ${
                                  selectedDocument?.id === doc.id
                                    ? 'bg-blue-100 dark:bg-blue-900'
                                    : 'hover:bg-gray-100 dark:hover:bg-gray-800'
                                }`}
                                onClick={() => handleDocumentClick(doc)}
                              >
                                <div className="flex items-center justify-between">
                                  <div className="flex items-center space-x-3">
                                    <div className={`p-2 rounded-full ${getStatusColor(doc.processing_status)}`}>
                                      <FileText className="h-4 w-4 text-white" />
                                    </div>
                                    <div className="truncate">
                                      <p className="font-medium truncate">{doc.filename}</p>
                                      <p className="text-xs text-gray-500 dark:text-gray-400">
                                        {formatDate(doc.upload_date)} • {formatFileSize(doc.file_size)}
                                      </p>
                                    </div>
                                  </div>
                                  <div className="flex items-center">
                                    {getStatusIcon(doc.processing_status)}
                                  </div>
                                </div>
                              </div>
                            ))
                          ) : (
                            <div className="text-center py-8">
                              <FileText className="h-12 w-12 mx-auto text-gray-400" />
                              <h3 className="mt-2 text-sm font-medium text-gray-900 dark:text-gray-100">No documents found</h3>
                              <p className="mt-1 text-sm text-gray-500 dark:text-gray-400">
                                {searchQuery ? 'Try a different search term' : 'Get started by uploading a document'}
                              </p>
                              <div className="mt-6">
                                <Button onClick={() => setShowUploadDialog(true)}>
                                  <Upload className="h-4 w-4 mr-2" />
                                  Upload Document
                                </Button>
                              </div>
                            </div>
                          )}
                        </div>
                      </ScrollArea>
                    </CardContent>
                  </Card>
                </div>

                {/* Document Details */}
                <div className="lg:col-span-2">
                  <Card className="h-full">
                    {selectedDocument ? (
                      <>
                        <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
                          <div>
                            <CardTitle>{selectedDocument.filename}</CardTitle>
                            <CardDescription>
                              Uploaded on {formatDate(selectedDocument.upload_date)}
                            </CardDescription>
                          </div>
                          <div className="flex items-center space-x-2">
                            <Button variant="outline" size="icon">
                              <Download className="h-4 w-4" />
                            </Button>
                            <Button variant="outline" size="icon">
                              <Eye className="h-4 w-4" />
                            </Button>
                            <Button 
                              variant="outline" 
                              size="icon"
                              className="text-red-500 hover:text-red-600"
                              onClick={() => handleDeleteDocument(selectedDocument.id)}
                            >
                              <Trash2 className="h-4 w-4" />
                            </Button>
                          </div>
                        </CardHeader>
                        <CardContent>
                          <div className="grid grid-cols-2 gap-4 mb-4">
                            <div className="space-y-1">
                              <p className="text-sm font-medium text-gray-500 dark:text-gray-400">File Type</p>
                              <p>{selectedDocument.file_type}</p>
                            </div>
                            <div className="space-y-1">
                              <p className="text-sm font-medium text-gray-500 dark:text-gray-400">File Size</p>
                              <p>{formatFileSize(selectedDocument.file_size)}</p>
                            </div>
                            <div className="space-y-1">
                              <p className="text-sm font-medium text-gray-500 dark:text-gray-400">Status</p>
                              <div className="flex items-center">
                                {getStatusIcon(selectedDocument.processing_status)}
                                <span className="ml-1 capitalize">{selectedDocument.processing_status}</span>
                              </div>
                            </div>
                            <div className="space-y-1">
                              <p className="text-sm font-medium text-gray-500 dark:text-gray-400">Chunks</p>
                              <p>{selectedDocument.chunks_count || 'N/A'}</p>
                            </div>
                          </div>

                          <Separator className="my-4" />
                          
                          {selectedDocument.processing_status === 'completed' ? (
                            <div className="space-y-4">
                              <div>
                                <h3 className="text-lg font-medium">Document Analysis</h3>
                                <p className="text-sm text-gray-500 dark:text-gray-400">
                                  This document has been processed and is ready for AI queries.
                                </p>
                              </div>
                              
                              <div className="grid grid-cols-2 gap-4">
                                <Card>
                                  <CardHeader className="pb-2">
                                    <CardTitle className="text-sm">Entities Extracted</CardTitle>
                                  </CardHeader>
                                  <CardContent>
                                    <div className="text-2xl font-bold">
                                      {selectedDocument.entities_extracted || 'N/A'}
                                    </div>
                                  </CardContent>
                                </Card>
                                
                                <Card>
                                  <CardHeader className="pb-2">
                                    <CardTitle className="text-sm">Processing Time</CardTitle>
                                  </CardHeader>
                                  <CardContent>
                                    <div className="text-2xl font-bold">
                                      {selectedDocument.processing_time ? `${selectedDocument.processing_time.toFixed(1)}s` : 'N/A'}
                                    </div>
                                  </CardContent>
                                </Card>
                              </div>
                              
                              <Button 
                                className="w-full"
                                onClick={() => {
                                  setShowChatDialog(true);
                                }}
                              >
                                <MessageSquare className="h-4 w-4 mr-2" />
                                Ask Questions About This Document
                              </Button>
                            </div>
                          ) : selectedDocument.processing_status === 'processing' ? (
                            <div className="text-center py-8">
                              <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-500 mx-auto"></div>
                              <h3 className="mt-4 text-lg font-medium">Processing Document</h3>
                              <p className="mt-2 text-sm text-gray-500 dark:text-gray-400">
                                Your document is being analyzed. This may take a few minutes.
                              </p>
                            </div>
                          ) : selectedDocument.processing_status === 'failed' ? (
                            <Alert variant="destructive">
                              <AlertCircle className="h-4 w-4" />
                              <AlertTitle>Processing Failed</AlertTitle>
                              <AlertDescription>
                                There was an error processing this document. Please try uploading it again.
                              </AlertDescription>
                            </Alert>
                          ) : (
                            <div className="text-center py-8">
                              <Clock className="h-12 w-12 mx-auto text-gray-400" />
                              <h3 className="mt-2 text-lg font-medium">Pending Processing</h3>
                              <p className="mt-2 text-sm text-gray-500 dark:text-gray-400">
                                This document is in the queue for processing.
                              </p>
                            </div>
                          )}
                        </CardContent>
                      </>
                    ) : (
                      <div className="flex flex-col items-center justify-center h-full py-12">
                        <FileText className="h-16 w-16 text-gray-400" />
                        <h3 className="mt-4 text-lg font-medium">No Document Selected</h3>
                        <p className="mt-2 text-sm text-gray-500 dark:text-gray-400 text-center max-w-md">
                          Select a document from the list to view details or upload a new document to get started.
                        </p>
                        <Button 
                          className="mt-6"
                          onClick={() => setShowUploadDialog(true)}
                        >
                          <Upload className="h-4 w-4 mr-2" />
                          Upload Document
                        </Button>
                      </div>
                    )}
                  </Card>
                </div>
              </div>
            )}
          </TabsContent>

          {/* AI Chat Tab */}
          <TabsContent value="chat" className="space-y-4">
            <Card className="h-[calc(100vh-200px)]">
              <CardHeader>
                <CardTitle>AI Chat</CardTitle>
                <CardDescription>
                  Ask questions about your documents using natural language
                </CardDescription>
              </CardHeader>
              <CardContent className="h-full">
                <QueryInterface />
              </CardContent>
            </Card>
          </TabsContent>
        </Tabs>
      </main>

      {/* Upload Dialog */}
      <Dialog open={showUploadDialog} onOpenChange={setShowUploadDialog}>
        <DialogContent className="sm:max-w-md">
          <DialogHeader>
            <DialogTitle>Upload Document</DialogTitle>
            <DialogDescription>
              Upload a document to process and analyze with AI.
            </DialogDescription>
          </DialogHeader>
          <div className="py-4">
            <DocumentUpload onUploadComplete={handleUploadComplete} />
          </div>
        </DialogContent>
      </Dialog>

      {/* Chat Dialog */}
      <Dialog open={showChatDialog} onOpenChange={setShowChatDialog}>
        <DialogContent className="sm:max-w-4xl h-[80vh]">
          <DialogHeader>
            <DialogTitle>Chat with Document: {selectedDocument?.filename}</DialogTitle>
            <DialogDescription>
              Ask questions about this document using natural language.
            </DialogDescription>
          </DialogHeader>
          <div className="py-4 h-full">
            <QueryInterface documentId={selectedDocument?.id} />
          </div>
        </DialogContent>
      </Dialog>

      {/* Processing Documents Notification */}
      <AnimatePresence>
        {processingDocuments.length > 0 && (
          <motion.div
            initial={{ opacity: 0, y: 50 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0, y: 50 }}
            className="fixed bottom-4 right-4 z-50"
          >
            <Alert className="w-80">
              <Clock className="h-4 w-4" />
              <AlertTitle>Processing Documents</AlertTitle>
              <AlertDescription>
                {processingDocuments.length} document{processingDocuments.length !== 1 ? 's' : ''} being processed.
                <Progress 
                  value={50} 
                  className="h-1 mt-2"
                  indeterminate
                />
              </AlertDescription>
            </Alert>
          </motion.div>
        )}
      </AnimatePresence>
    </div>
  );
};

export default Dashboard;

